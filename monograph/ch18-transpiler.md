# Chapter 18. Notes for a UI Builder transpiler

## 18.1 What this chapter is for

### 18.1.1 The gap: page content

One part of UI Builder has no text form today. That part is the content of a page.

The Fluent SDK is the ServiceNow tool that builds records from TypeScript source. Its version 4.14.3 can do three things for a workspace from code. [SDK]

- `Workspace()` makes the workspace and its standard pages.
- `UxListMenuConfig()` makes the list menu.
- `Applicability()` makes an audience. An audience is a named group of users, chosen by role.

A fourth function, `Record()`, accepts a raw row of any `sys_ux_*` table. [SDK] [TEST]

But nothing in the SDK describes what is on a page. [SDK] The content of a page is JSON in one row of the table `sys_ux_macroponent`. Five fields hold it:

| Field | What it holds |
|---|---|
| `sys_ux_macroponent.composition` | The components on the page, with their property values and event mappings. |
| `sys_ux_macroponent.layout` | Where each component sits. |
| `sys_ux_macroponent.data` | The data resources of the page. |
| `sys_ux_macroponent.state_properties` | The client state parameters of the page. |
| `sys_ux_macroponent.internal_event_mappings` | The handlers for events of the page itself. |

`Record()` takes these five fields as plain strings. It does not check them and it does not help to write them. [SDK] [GH] So an author must know the JSON grammar by heart, or must use UI Builder.

The UI Builder transpiler fills this gap. A transpiler is a tool that turns one form of a program into another form. This one is a system prompt. Its first version is from 2026-11-28, and the current one is v1.10 (section 18.13.16). The prompt lets a model read a page description in plain text. The model then writes the page JSON and the rows around it.

Chapters 4 to 8 give the JSON grammar in full. This chapter gives the rest of what a generator needs:

- the rows that must stand around the page row, so that an instance accepts the page;
- the ids and names that the JSON must agree with;
- the file form that carries the rows to an instance;
- the tests that prove each rule.

### 18.1.2 How each section serves the gap

The owner already has a transpiler of this kind for Flow Designer. That prompt makes a model write flows as update set XML. An update set is a ServiceNow container that carries record changes from one instance to another. Update set XML is the file form of that container.

Every section below serves one question: can a model write a page that loads, opens in UI Builder and runs?

| Section | What it gives | Why page content needs it |
|---|---|---|
| 18.2 | The strength of our evidence | A rule for page JSON is only as good as its source. |
| 18.3 | The output forms | The page JSON must travel in one of them. |
| 18.4 | Method ideas from the Flow Designer transpiler | The same test method fits page JSON. |
| 18.5 | Platform sys_ids | Page JSON names components, data resources and events by sys_id. |
| 18.6 | The smallest record sets | A page row alone does not load. Set C is the page content example. |
| 18.7 | Rules for ids and names | The JSON and the rows around it must use the same ids. |
| 18.8 | Business rules that fill fields | A generator skips the save step, so it must write those values. |
| 18.9 | The update set XML wrapper | The wrapper carries the page row to an instance. |
| 18.10 | Scope rules | Event names and URLs in the JSON change with the scope. |
| 18.11 | What breaks | Most known failures are faults in page JSON or its links. |
| 18.12 | Open questions | Each one is a rule that the prompt cannot state yet. |
| 18.13 | The test plan | Each catalogue feature becomes a generated page and a check. |
| 18.14 | Notes for the prompt | The rules in the form that a model needs. |

Some terms come back in every section. This list defines each one once.

| Term | Meaning in this chapter |
|---|---|
| sys_id | The 32-character key of a record. |
| Experience | One `sys_ux_page_registry` row with its `sys_ux_app_config` row. It is one web application with its own URL path. |
| Macroponent | One `sys_ux_macroponent` row. It holds a page, a component or a shell as JSON. |
| Page | A `sys_ux_app_route` row plus a `sys_ux_screen_type` row. UI Builder shows them as one page. |
| Variant | One `sys_ux_screen` row plus the page macroponent that it shows. |
| Data broker | A record that defines a data resource. A data resource is a named source of data on a page. |
| ACL | Access control list: a `sys_security_acl` row that allows or denies an operation. |
| Scope | The application that owns a record. The field `sys_scope` holds it. |
| PDI | Personal developer instance. Ours is dev435256. |
| Fluent | The TypeScript language of the ServiceNow SDK. A Fluent project builds records from source code. |
| Business rule | A server script that runs when a record is inserted, updated, deleted or shown. |
| Component | A building block of a page, such as a heading or a button. One node in `composition` places one component. |
| Catalogue | The feature catalogue of Chapters 17a, 17b and 17c. Each row has an id such as `F-EDT-198`. |

Two more evidence tags appear in this chapter. [NPM] marks a fact that we read in the source of an npm package. [GH] also covers repositories on GitLab.

## 18.2 What our evidence proves

A reader must know how strong each rule is. This section says what this project tested and what it only read.

| Evidence | What we did | What it proves |
|---|---|---|
| UI Builder write test | We made two experiences in UI Builder on the PDI. One was in scope `x_906694_tt10` and one was in Global. Each got one page. We read `sys_update_xml` afterwards. | The exact rows and fields that UI Builder writes for an empty experience and an empty page. [TEST] |
| Fluent write test | We built and installed two Fluent apps on the PDI. One had scope `x_906694_uibm_a`. One was a named app with scope string `global`. | The rows that `Workspace()`, `UxListMenuConfig()`, `Applicability()` and `Record()` write. Also which fields the instance fills at install. [TEST] |
| URL test | We opened four test experiences in a browser. | The URL prefix for each scope case. [TEST] |
| PDI reads | We queried tables, dictionary rows and business rules. We read the scripts of the main business rules. | Field names, defaults, platform sys_ids and the rules that fill fields. [PDI] |
| Share update sets | We read 27 update set files from ServiceNow Share. We never imported them. | Real XML for real apps: the wrapper, the row sets and the JSON forms. [SHARE] |
| GitHub app exports | We read three exported apps and 25 community repositories. | The same record model in source control form. [GH] |
| GitLab app exports | We read seven repositories from GitLab. Five hold UI Builder rows. | A filled `sys_ux_macroponent.form_factors`, the value type `CLIENT_RESPONSIVE_QUERY`, and rows that a generator can skip. [GH] |
| The Cafeteria app | We read one small scoped workspace app from GitHub. Videos of one series show how its author built it. | The rows that each UI Builder step wrote, with time stamps. It gives ten expected outputs (section 18.13.10). [GH] [VID ws0r7SJjJvg 1:20] |
| Component CLI source | We read the npm package `@servicenow/cli` in versions 24.0.1 and 30.2.0. Later, test B1-20 ran four deploys with 30.2.0, two of them with `--force`. [TEST] | How the component deploy makes sys_ids and what `generate-update-set` writes. [NPM] |
| Videos | We read 544 transcripts. | What people did by hand and what failed for them. [VID] |

| Import tests | We generated 30 update set files by script. We loaded, previewed and committed each one on the PDI. Then we opened the runtime URL and UI Builder. | A hand-made page XML loads, runs and opens in UI Builder. Section 18.2.1 gives the proven rules. [TEST] |
| UIBT test run | On 2026-11-27 we ran 51 generated test cases on the PDI, in five batches. Two more batches on 2026-11-28 brought the count to 58. Most went in through the Table API. Two went in as update set files. Four went in as a Fluent app. The backlog batches J, O, K and L of 2026-11-28 added 26 cases. So 84 cases have run. Batch K sent 14 more update set files. Test UIBT-226 of 2026-11-28 installed a third Fluent app five times and read the rows back. | Which JSON shapes and row sets work when a tool writes them. Section 18.13 has the result table. [TEST] |
| Prompt v1.0 construct tests | On 2026-11-29 a model wrote 25 answers (tests T1 to T12, update set path and Fluent path) from the prompt alone. A tester applied each one on the PDI as written and ran checks I, Q, R and B; later N by impersonation. | Which rules of the prompt hold when a model follows them, and 28 facts that the earlier tests had missed. Section 18.13.13 has the result. [TEST] |
| Prompt v1.1 reruns | On 2026-11-29 a model wrote again the 13 runs that had failed (tests T3 to T9), from prompt v1.1 alone, with new names (UIBM Q). Testers applied them on the PDI as written. | 12 of 13 passed; the one failure (T4 path C) and 7 new platform facts. Section 18.13.14 has the result. [TEST] |
| Prompt v1.2 to v1.9 reruns | From 2026-11-29 to 2026-11-30 a model wrote the 12 construct tests again with each version, 26 to 29 runs each time. | 224 of 226 runs passed with no hand fix. The two failures are one fault in v1.8. Section 18.13.15 has the table. [TEST] |
| Native game (test OPS-1) | On 2026-12-24 a whole browser game ran on the PDI: 16 UI Builder pages in one Fluent app, written with prompt v1.9 plus extra tools and tests. | Pages with clocks, scripts, sub-pages, charts, lists and two roles work together. The faults on the way became prompt v1.10. Section 18.13.16. [TEST] |
| Two small games from the prompt alone (tests PV110-T13 and PV110-T14) | On 2026-12-24 a fresh model wrote one small game for the Fluent path and one for the update set path. It had only the first draft of prompt v1.10 and its tools. | Both ran at the first try with no hand fix. Section 18.13.16. [TEST] |
| Prompt v1.10 full round (tests PV110-T1 to PV110-T13) | On 2026-12-24 a model wrote the 12 construct tests again, and the small game T13 a second time, 29 runs in all. | 26 passed with no hand fix. T4 is partial on both paths, and so is the second run of T13. Section 18.13.16. [TEST] |
| Two more native games (tests PONDLIGHT and AD2027) | On 2026-12-24 two more games ran on the PDI, each as a scoped Fluent app: a page that moves all the time, and a board of 99 cards with windows. | What the stock components can do for sound, keys, shapes and speed, and new faults without a message. Section 18.13.17. [TEST PONDLIGHT] [TEST AD2027] |

One fact matters more than the others. **This project has now imported generated update sets of `sys_ux_*` rows.** A hand-made page XML loads, opens in UI Builder and runs. [TEST] Section 18.2.1 gives the results. The import tests cover the smallest page only. A later test wrote set C through the Table API, and that page works too (section 18.6.3). [TEST] Test UIBT-23-XML then imported set C as an update set file. It works too. [TEST] The test run of 2026-11-27 added 51 test cases (section 18.13). [TEST]

Two limits apply to every test result in this chapter. First, the import tests and the first run of UIBT-23 ran on UI Builder 30.0.31. The instance was updated to UI Builder 30.1.12 on 2026-11-27, and all later tests ran on that version. Second, only the user `admin` opened the generated pages in the runs of 2026-11-27. On 2026-11-28 users without the admin role opened five of them: "UIBM Gen C", "UIBM T23X", "UIBM T09", "UIBM T07" and "UIBM T27" (tests UIBT-09, UIBT-07 and UIBT-27). [TEST] On 2026-11-29 impersonated users without the admin role opened the six pages of the prompt v1.0 tests T10 and T12, in all four scope cases (Chapter 15, section 15.4.13). [TEST] On 2026-12-24 a user with only the player role used the game of test OPS-1 (Chapter 15, section 15.4.14). [TEST] The small game PV110-T14 was played as `admin` only. PV110-T13 was also played by an impersonated user with only `itil` (`tests/prompt-v1.10/results-N.md`). [TEST] For all other pages, access by such a user is still untested.

Many rules below still come from what the builder wrote, what real exports hold and what speakers showed. Section 18.13 lists the tests that are still open.

### 18.2.1 Import tests: what is now proven

We ran the import tests on the PDI dev435256 on 2026-11-27. The full notes are in `notes/instance/import-tests.md`. The step log is `tests/import/LOG.md`. The screenshots are in `tests/import/shots/`. Every result in this section is [TEST].

**The main result.** A hand-made update set of 10 rows works with no repair step.

- The preview gave 0 preview problems. A preview problem is a row in `sys_update_preview_problem`.
- All 10 rows had `insert` and `commit` in `sys_update_preview_xml`.
- The commit ended with the message "Update set committed".
- The runtime URL `/now/uibm-it-1/home` showed the heading "UIBM IT 1 works".
- UI Builder opened the experience and the page. The canvas showed the heading. The content tree showed "Heading 1". The browser console showed no error.
- UI Builder wrote nothing when it opened the experience and the page.

![The hand-made page of the import test at its runtime URL](../images/12-import-test-runtime.jpg)

We loaded 30 sets in all. Every set had 0 preview problems. Every commit succeeded.

**The exact minimal record set.** These 10 rows are enough for an experience that runs and opens in UI Builder.

| No. | Table | The row in the test |
|---|---|---|
| 1 | `sys_ux_app_config` | The app configuration. |
| 2 | `sys_ux_page_registry` | The experience with the path `uibm-it-1`. |
| 3 | `sys_security_acl` | The route ACL `now.uibm-it-1.*` with type `ux_route` and operation `read`. |
| 4 | `sys_security_acl_role` | The role `canvas_user` on that ACL. |
| 5 | `sys_ux_page_property` | `chrome_header` |
| 6 | `sys_ux_page_property` | `chrome_footer` |
| 7 | `sys_ux_screen_type` | The screen collection. |
| 8 | `sys_ux_app_route` | The route `home`. |
| 9 | `sys_ux_macroponent` | The page with one Heading node. |
| 10 | `sys_ux_screen` | The variant. |

The set has no `sys_uib_screen_test_values` row. The fields `data`, `state_properties`, `internal_event_mappings` and `bundles` of the page row were empty. The committed rows kept `sys_created_on`, `sys_updated_on`, `sys_created_by` and `sys_mod_count` from the payload.

**The generator command.** The script is `tests/import/gen.py`. It makes fresh sys_ids on each run.

```
cd tests/import
python3 gen.py --path uibm-it-1
```

The command writes `out/uibm-it-1.xml` and `out/uibm-it-1.manifest.json`. The manifest lists the sys_ids. Other options make the test variants:

| Option | What it makes |
|---|---|
| `--scope tt10` | The same set in the scope `x_906694_tt10`. |
| `--node a`, `--node b`, `--node c` | A node with fewer keys. |
| `--lay <kind>` | A layout kind that differs from the node kind. |
| `--wrapper badhash`, `noguid`, `shuffle`, `nocols`, `noupdatename`, `notrans`, `mini` | One wrapper variant each. |
| `--t5` | The set with empty generated names and a faulty page. |
| `--t12 orderA,orderB[,conditionB[,conditionA]]` | Two variants on one screen collection. |

**What the first UI Builder Save normalises.** With nothing touched, the Save button is disabled. We selected the heading, and we opened and cancelled the preset picker. Then Save was enabled. Which of the two steps enabled it was not known in that test. In UI Builder 30.1.12, selecting a component is enough to enable Save (tests UIBT-20 and UIBT-32). [TEST] We pressed Save with no property changed. The Save rewrote these fields:

| Row and field | Before the Save | After the first Save |
|---|---|---|
| `sys_ux_macroponent.composition` | keys in the order of the file | The keys of every object are sorted by name. The node has the new key `"preset": null`. `propertyValues` has the new entry `"align": {"type": "JSON_LITERAL", "value": "start"}`. |
| `sys_ux_macroponent.required_translations` | `[{"message", "comment"}]` | Each entry has the new key `"code": ""`. The key order is `message`, `code`, `comment`. |
| `sys_ux_macroponent.data` | empty | `[]` |
| `sys_ux_macroponent.state_properties` | empty | `[]` |
| `sys_ux_macroponent.bundles` | empty | `[]` |
| `sys_ux_macroponent.internal_event_mappings` | empty | `{}` |
| `sys_ux_macroponent.layout`, `form_factors`, `props` | | no change |
| `sys_ux_screen.event_mappings` | empty | `[]` |

The same Save inserted one `sys_uib_screen_test_values` row. Its `macroponent` field names the page. Its `screen` field is empty. Its `macroponent_config` is `{}`. `align` came from selecting the component, not from the Save (test UIBS-09). [TEST] In that test the selected Heading got `align` and four other default properties plus `"preset": null`. A Heading that was never selected got nothing in the same Save. A second Save with a new label changed only the `message` in `composition` and in `required_translations`. None of these changes is needed for the page to run.

**What later tests changed in this table.** The table above is from UI Builder 30.0.31 and an update set import. The test run on UI Builder 30.1.12 gives four corrections. [TEST]

- `"preset": null` is added only to a node that was selected in the editor. A node that nobody selected stays the same, byte for byte (tests UIBT-20 and UIBT-32).
- A selected node also gets its default property values. In test UIBT-32 the selected container got seven default property values.
- No `align` key was added in the saves of tests UIBT-40 and UIBT-41. So `align` likely came from selecting the heading, not from the Save. [UNSURE]
- On a Table API insert, the platform already sorts the keys and adds `"code": ""`. Then the first Save has less to change. In tests UIBT-40 and UIBT-41 the Save changed no `composition`, no `layout` and no `required_translations`.

Three results are confirmed. The Save writes `[]` to `sys_ux_macroponent.bundles`. It writes `[]` to `sys_ux_screen.event_mappings`. It inserts one `sys_uib_screen_test_values` row with `macroponent` set and `screen` empty (tests UIBT-04, UIBT-20, UIBT-40). [TEST] The Save inserts this row even when a row with `screen` set exists for the same screen (test UIBT-04). [TEST] For an empty page, the Save also changes an empty `composition` to `[]` (test UIBT-04). [TEST]

**Which composition keys are optional.** The builder writes 14 keys on a node. A page node may leave out most of them.

- A node without `isHero`, `isNonDestructive`, `extensionPoints` and `items` renders and opens in the editor.
- A node may also leave out `eventMappings`, `slot`, `overrides`, `isHidden` and `styles`.
- A node needs only the properties that differ from the default. A node with only `propertyValues.label` renders.
- The smallest node that worked has `elementId`, `definition` and `propertyValues.label`. The label was a `JSON_LITERAL` string.
- Without `elementLabel` the row in the content tree has no name. So write `elementLabel`.

Test UIBT-102 later tested both open points. [TEST]

- The runtime does not need `scratchPad`. A column section rendered the same with the key and without it. `scratchPad` is editor memory only: without it the editor shows no column controls.
- A page with the three-key node was saved in UI Builder. The Save added `preset` and the default property values, and no other key.
- The editor rule "Remove orphaned page event handlers" needs the key `eventMappings` on every node. Without it the editor console shows one error for the node on each open. So write `"eventMappings": []` on every node.

**The layout rule.** Write `"version": "3.1.0"` in `sys_ux_macroponent.layout`.

- Without `version` the page is blank at runtime. The Heading is in the page, but its layout element `sn-layout` has no size.
- Without `version` the editor opens in the old layout mode. It shows a red "Update layout" button.
- With `version` and no `"flex-direction": "column"` style, the heading was laid out as a row item. It was 180 pixels wide.
- `templateId` and `queries` are not needed to render or to open in the editor.
- An empty `layout` field renders at runtime. But the editor canvas shows "Ready, set, build" and no heading. So do not leave the field empty.

**Wrapper facts.** All seven wrapper variants loaded, previewed with 0 problems, committed and rendered.

- A wrong `payload_hash` imports. We wrote `12345` on every row. The commit copied the wrong value to the local `sys_update_xml` row. Nothing checks it.
- A missing `update_guid` imports. The field `update_guid_history` was empty too.
- Shuffled rows import. Child rows stood before their parents in the file.
- Missing empty columns import. We left out every empty element of each payload, on these 8 tables.
- A payload without `sys_update_name` imports. The committed rows had `<table>_<sys_id>` in that field.
- A payload without the trailing `sys_translated_text` element imports.
- The smallest wrapper of section 18.9.5 imports.
- One file may hold several sets. Each one loads as its own retrieved set.

**A commit does not fill `api_name` or `unique_name`.** We committed a transform data broker with an empty `api_name`. We also committed two page properties with an empty `unique_name`. All three fields were still empty after the commit. So the two business rules that fill them did not act on the commit. The home page rendered with the empty `unique_name` values. Test UIBT-81 later showed that a broker with `api_name` set runs on a page. [TEST] Test UIBT-108 showed that a broker with an empty `api_name` runs too. The page binds it by sys_id and gets its output. [TEST] A call by API name from a script is not tested. [UNSURE]

**Broken composition JSON raises nothing.** One page row had `composition` text that was cut off in the middle. The preview showed 0 problems. The commit succeeded and showed no validation message. A `syslog` query for rows above the level info returned no rows. The platform stored the cut text as it was. The runtime showed "No content available. Contact your ServiceNow administrator for more information." The editor showed an empty content tree and the text "No URL and/or Screen". So a generator must check its JSON before it writes the file.

**The scoped form works.** The same set in the scope `x_906694_tt10` previewed with 0 problems and committed. The route ACL name was `x.906694.uibm-it-1s.*`. The page rendered at `/x/906694/uibm-it-1s/home`. We uploaded the file while the session scope was Global. The commit made a local update set in the application "TT10 Scoped Test". Section 18.10 gives two things that UI Builder showed for this experience.

**The variant choice rule.** We tested two variants on one screen collection, with no audiences.

1. A screen whose condition matches beats a screen with no condition. It wins even at a higher `order`: order 100 beat order 0.
2. Among screens whose conditions match, the lowest `order` wins.
3. Among screens with no condition, the lowest `order` wins.
4. A screen with no condition is the fallback when no condition matches.
5. With equal order and no condition, the screen with the lower `sys_ux_screen.sys_id` was shown. This rested on two samples. Test UIBT-109 proved it in 5 of 5 routes (section 18.7.9). [TEST]

**What these tests did not cover.** Later tests closed the first and the third point. The other points are still [UNSURE].

- A page with data resources, scripts or event mappings (set C) as an update set file. Test UIBT-23 later proved set C through the Table API (section 18.6.3). [TEST] Test UIBT-23-XML then proved set C as an update set file: 0 preview problems, a clean commit, and a page that runs. [TEST]
- A wrong `display_value` and a wrong `sys_update_xml.type`. Test UIBT-105 later tested both: neither does harm (section 18.9.4). [TEST]
- A second import of a changed row under the same sys_id. Test UIBT-00e later settled it. The changed row collides in the preview unless `update_guid_history` names the earlier `update_guid` (section 18.9.7). [TEST]
- A form save of a faulty page row, so the checks of `validateMacroponent`. Test UIBT-00f made that save later (section 18.8). [TEST]
- Audiences, inactive screens and a deleted default variant.
- The formula of `payload_hash`.

There is also good indirect evidence that record-level writes work. A speaker pasted JSON into `sys_ux_macroponent.layout` and `sys_ux_macroponent.composition` on a blank page record. The components then showed in UI Builder after a refresh. [VID 3KDrbJK25FA 11:00] A second video shows the same with a new page. [VID NxDBVxHlNJU 4:58] A third speaker changed a heading label inside `composition` on the record. UI Builder and the runtime both showed the new label. [VID QjHOqdHRybk 32:00]

A ServiceNow speaker also gives a warning: "I would never suggest creating or editing a macroponent in core UI." [VID QjHOqdHRybk 30:18] A typing mistake in the JSON can break a page. Nothing outside UI Builder checks the JSON for meaning. [VID nJF6zyjL0M0 37:05] So a transpiler must copy the builder's shapes exactly.

## 18.3 Output targets

A transpiler can write one of three output forms.

![The two output paths from a page description to instance rows](../diagrams/ch18-targets.svg)

### 18.3.1 Target 1: update set XML

The model writes one XML file. The file holds one `sys_remote_update_set` element and one `sys_update_xml` element for each record. A person loads the file in **Retrieved Update Sets**, then previews it, then commits it.

Evidence for this target:

- All 27 Share files use this form, and they hold the full range of UX records. [SHARE]
- The Flow Designer transpiler uses the same form on the same PDI. Its tests prove the method there for flow tables. [TEST]
- Every main UX table extends `sys_metadata` and has `update_synch=true`. So each row is an application file that update sets carry. [PDI]
- The ServiceNow CLI can write a custom component as an update set in place of a deploy. [VID PdfKkQXckoU 22:30] The speaker says that such a set loads without a matching scope name. [VID PdfKkQXckoU 22:30] The CLI made one Share file that way. Its `sys_created_by` is `CLI`. [SHARE]
- The package source names the command: `generate-update-set`. It exists from version 24.0.0 of `@servicenow/cli`. It writes the file `.now-cli/sys_remote_update_set_<32 hexadecimal characters>.xml`. The file holds one `sys_remote_update_set` element with `sys_update_xml` rows, each with the action `INSERT_OR_UPDATE`. [NPM] So ServiceNow's own tool for components uses the same file form as this target.

### 18.3.2 Target 2: Fluent source

The model writes TypeScript for a Fluent project. A person runs `now-sdk build` and `now-sdk install`. `Workspace()` writes the 23 standard workspace rows. `UxListMenuConfig()` and `Applicability()` write the list menu and audiences. `Record()` writes any other row. The install applies dictionary defaults and runs no business rule (test UIBT-226). [TEST] A row removed from the source is deleted from the instance by the next install. [TEST]

Evidence for this target:

- `Record()` accepted `sys_ux_data_broker_transform`, `sys_ux_client_script_include` and `sys_ux_page_property` rows. The build gave no error and no warning. [TEST]
- A community repository shows what `now-sdk` writes when it pulls UI Builder work into a project. It writes plain `Record({ table: 'sys_ux_macroponent', data: {...} })` calls. The JSON columns are template strings. [GH]
- The install creates no update set. It writes `sys_update_version` rows and one `sys_upgrade_history` row. [TEST]
- The install did not run two business rules. `sys_ux_data_broker_transform.api_name` and `sys_ux_page_property.unique_name` stayed empty. [TEST]
- Test UIBT-80 wrote set C as 12 `Record()` and `Acl()` rows. The app installed with every row unchanged. The page runs at `/x/906694/uibm-t80/home` and opens in UI Builder with no repair step. [TEST]
- `Record()` works for `sys_ux_macroponent`, `sys_ux_screen`, `sys_ux_app_route`, `sys_ux_screen_type`, `sys_ux_client_script` and `sys_uib_screen_test_values` (test UIBT-80). [TEST]
- The install ran no business rule in that test. `sys_ux_macroponent.required_translations` stayed as the source wrote it. [TEST]

### 18.3.3 Target 3: both

The model writes Fluent for the parts that Fluent has functions for. It writes page content as `Record()` rows in the same project. Or it writes page content as XML in the project's `metadata` folder. Both forms work. Test UIBT-132 put one `record_update` file with a page macroponent into `metadata/update`. The build copied the file with no change to `dist/app/update/`. After the install the row exists in the application scope with `sys_mod_count` 0 and every field as in the file. The instance filled only `sys_name` and `disable_auto_reflow` = false. [TEST] `now-sdk transform` with no `--from` left the file in place and wrote no Fluent for it. [TEST] That page had no route, so no runtime check ran. The first form works too. Test UIBT-82 used `Workspace()`, a list menu, a `Record()` page and a `Record()` page property with `unique_name` in one project. All 51 rows installed unchanged, and the page, the list and the home page render. [TEST] The `sys_ux_app_config` sys_id for the `Record()` rows must come from `keys.ts` after a first build. [TEST]

### 18.3.4 Comparison

| Point | Update set XML | Fluent source |
|---|---|---|
| Needs on the author's machine | Nothing. The output is one file. | Node.js, the SDK and a project folder. [SDK] |
| Needs on the instance | The **Retrieved Update Sets** module. | An SDK login to the instance. [SDK] |
| Works without an application | Yes. A Global set needs no app record. [SHARE] | No. Every project is an application with a `scope` and a `scopeId`. [SDK] |
| Global scope case | Direct: `sys_scope` = `global`. [SHARE] | Not direct. A project with `scope: "global"` makes a named app in global scope. [TEST] |
| sys_id control | The file states every sys_id. | The build makes each sys_id from the `$id` key and stores it in `keys.ts`. [SDK] A 32-character hexadecimal `Now.ID` key gives exactly that sys_id (test UIBT-80). [TEST] |
| Cross-references inside JSON | The model writes the sys_ids as text. | The model fixes each sys_id with a 32-character hexadecimal `Now.ID` key. The build then uses exactly that sys_id, so JSON can name the row (test UIBT-80). [TEST] |
| Default values | A set that left out every empty element imported and rendered (section 18.2.1). [TEST] A commit applies no dictionary default (test UIBT-104). [TEST] 20 fields were left out, and none got its default. A boolean reads `false`. Without `active` the experience is "Page not found". | The build writes no element for a field that the source leaves out. `Record()` "does not populate fields with their platform default values". [SDK] That sentence describes the build output only. The install applies the dictionary defaults: every built element has `apply_defaults="true"` (test UIBT-226). [TEST] `sys_ux_page_registry.active` read `true` with no element in the file. |
| Business rules | A commit did not fill `api_name` or `unique_name`. [TEST] It did not run "Enforce unique URL path" or "Update Ux Route ACLs", and it did not fill `required_translations` (test UIBT-104). [TEST] A read after the commit shows `sys_ux_applicability.api_name`, but the commit does not store it: the field is a calculated field (test UIBT-226). [TEST] The other rules are not tested. [UNSURE] | The install skipped two. [TEST] In test UIBT-80 the install ran no rule: `required_translations` stayed as written. [TEST] Test UIBT-226 saw no rule run in five installs: no path check, no ACL rename, no `specificity`, no helper rows of an action (section 18.8.1). [TEST] An install drops a row with a duplicate stored `api_name` and still says "Installation completed". [TEST] |
| Preview before change | Yes. Share authors tell users to preview and then accept or fix each error. [SHARE] | No preview. The install has a rollback record. [TEST] |
| Later hand edits in UI Builder | They go to the current update set as normal. | They come back by `now-sdk transform` as overrides or unhandled records. [SDK] Test UIBT-83 proved this for changes made through the Table API and for a real Save in UI Builder. [TEST] After the Save, `transform` changed `composition.json` in place. It added `bundles: '[]'`, `event_mappings: '[]'` and the node keys `preset` and `align`. It wrote a new `sys_uib_screen_test_values` row as a `generated/other` file. |
| Review of the output | XML with JSON inside is hard to read in a diff. [VID 5FiBPnuB-Vc 44:49] | The same JSON sits in template strings. |
| Size of the fixed part | The full wrapper has 28 fields on the set element and 24 fields on each row. The smallest real wrapper has 13 and 12. [SHARE] | A `Record()` call has four keys. [SDK] |
| Two scopes in one output | One file can hold a parent set and child sets. [SHARE] | One project is one scope. [SDK] |

The cross-reference row needs one more note. A page macroponent names its client scripts by sys_id inside `composition`. Each client script names its macroponent in `sys_ux_client_script.macroponent`. So the two rows point at each other. In XML this is easy, because the file fixes both ids. In Fluent, `Record()` takes another record constant in a reference field. It gives no way to put that record's id inside a JSON string. [SDK] The pulled project in the community repository uses literal 32-character ids as `$id` keys. [GH] That is the way to do it. Test UIBT-80 wrote `Now.ID['<32 hexadecimal characters>']` keys, and each row got exactly that sys_id. [TEST] The SDK guide `now-id-guide.md` forbids invented sys_ids, but the build does not check. [TEST]

### 18.3.5 Recommendation

Start with update set XML. The reasons are:

1. It covers all three scope cases with one form.
2. The file states every id, so JSON cross-references are simple.
3. The owner's Flow Designer tools already generate, upload, preview and commit this form.
4. Real examples of every needed row exist in this form. [SHARE]
5. The import tests proved this form for the smallest page, in Global and in an `x_` scope (section 18.2.1). [TEST]

Add Fluent as a second target later. It fits a team that already keeps an app as a Fluent project. The cross-reference question is answered: a 32-character hexadecimal `Now.ID` key fixes the sys_id (test UIBT-80). [TEST]

### 18.3.6 A path that is not a target: the component CLI deploy

A custom component is a component that a developer writes in code. The developer sends it to an instance with the command `snc ui-component deploy`. The command `snc ui-component` is the npm package `@servicenow/cli`, run by the `snc` program as an extension. [NPM] The newest version on npm was 30.2.0 when we checked on 2026-11-27. In that version the old command `now-cli login` only prints a notice that it is deprecated. The login comes from a profile of `snc`. [NPM] Chapter 12 describes the tool.

This path cannot carry a page. But three facts from its source matter to a page generator. [NPM]

1. **The deploy writes rows through the Table API.** It also uses the attachment API and `/api/now/appcreator`. The tool makes no update set call. The instance still records these writes in `sys_update_xml`. [TEST] The rows go to a new `Default` update set of the component application. [TEST]
2. **The deploy computes its sys_ids.** Each id is the md5 hash of a fixed text. The text starts with `tectonic-mvp:` and holds the component tag. Examples are `md5("tectonic-mvp:component:<tag>")` for the `sys_ux_lib_component` row and `md5("tectonic-mvp:<tag>:macroponent")` for the `sys_ux_macroponent` row. So one tag gives the same sys_ids on every instance. A page generator can then compute the `definition.id` of a custom component from its tag. We read this rule in version 24.0.1. Test B1-20 confirmed it with version 30.2.0. [TEST] The component, the macroponent and one event got the computed sys_ids. [TEST] Chapter 12, section 12.8.13, gives the full rule.
3. **`deploy --force` deletes pages.** With `--force`, the deploy deletes every `sys_ux_macroponent` row in the target scope that is not part of the component build. A UI Builder page is a `sys_ux_macroponent` row. So a forced deploy into a scope that holds generated pages deletes those pages. Keep custom components in their own scope. Never use `--force` in a scope that holds pages. A test with version 30.2.0 proved the delete, first with a decoy page row and then with a live page variant. [TEST] The `sys_ux_screen` row of that variant stayed, with an empty `macroponent` field. [TEST] The runtime then showed the next variant with no error. [TEST] So a missing page can go unseen.

Round 2 of test B1-20 adds these facts for a page generator. [TEST]

- A generator can place a custom component. The node has the same minimal form as a node of a standard component. [TEST]
- In that node, `definition.id` is the `sys_ux_macroponent.sys_id` of the component and `definition.type` is `MACROPONENT`. [TEST]
- The test node held `elementId`, `elementLabel`, `definition` and two `propertyValues` of the type `JSON_LITERAL`. [TEST]
- The layout item was `{"element_id":"uibm_hello_1","styles":{}}` in `layout.default.items`. [TEST]
- The page rendered the component, and UI Builder opened the page with no error. [TEST]
- The page was in Global and the component in an `x_` scope. So a page can use a component of another scope. [TEST]
- A forced deploy kept the macroponent sys_id. The page still rendered afterwards. [TEST]

One more fact matters for a generator that writes rows through the Table API. [TEST]
A POST with `sys_scope` and `sys_package` in the body made the row in Global. [TEST]
The current application of the session was Global, and the instance ignored both body fields. [TEST]
The same POST with the URL parameter `sysparm_transaction_scope=<sys_app sys_id>` made the row in that application scope. [TEST]

The third fact is a safety rule for the tests of section 18.13. It is also item 35 in section 18.11.

## 18.4 Method ideas from the Flow Designer transpiler

The Flow Designer project gives a working method. This section takes the method only. Nothing here is a fact about UI Builder.

| Idea | How it applies here |
|---|---|
| Generate with small tools | Keep helper scripts that build the wrapper, make sys_ids and escape payloads. The model writes the record content. |
| Import through the browser | Upload at `upload.do`, then preview, then commit. The owner allowed unattended test writes on the PDI only. |
| Check the log after each import | Read the preview problems and the commit log before any other check. |
| Read results with `now-sdk query` | Query each table for the generated sys_ids. Compare field by field. |
| Use fresh sys_ids | A second import of a changed record gave a preview collision there. New ids for each test avoid that. |
| Name test records with a test number | The flow tests used names such as "TT19 Echo". A prefix makes clean-up and queries simple. |
| Keep a test index | One file lists each test, what it proves, and its result. The prompt points at that file. |
| Version the prompt in the file name | A minor number for a new or corrected rule. A major number when the default way of generating changes. |
| Keep the knowledge when the prompt gets shorter | A check script compared old and new prompt for missing ids, keys and table names. |
| Mark what ran | A catalogue entry gets a mark only after a runtime test passed. |
| Do not depend on a release | Test on the release at hand. State the release next to the result. |
| Compare with a builder-saved copy | Save the same thing once in the real builder. Keep its XML as a fixture. Compare the generated XML with it. |

![A Retrieved Update Set in the state Previewed, with one preview problem. The set is from an older Flow Designer transpiler test.](../images/req-ch18-01.jpg)

The last idea is the most useful one for UI Builder. For each feature, a person does the step once in UI Builder. The rows that the builder writes become the fixture. Our two write tests already work this way. [TEST]

## 18.5 Platform sys_ids that a generator must know

A page export never holds the shells, templates and components that it uses. It names them by sys_id. [GH] [SHARE] The ids below are the same in every source that we read. A generator can write them as constants.

| sys_id | Table | Name | Used in | Evidence |
|---|---|---|---|---|
| `19be392623033300f4b4c50947bf65ba` | `sys_ux_macroponent` | Page Template | `sys_ux_macroponent.extends` on every page | [TEST] [PDI] |
| `c276387cc331101080d6d3658940ddd2` | `sys_ux_macroponent` | Workspace App Shell | `sys_ux_page_registry.root_macroponent`, `sys_ux_app_route.parent_macroponent`, `sys_ux_screen.parent_macroponent` | [TEST] [PDI] |
| `b66bf1075b31101016fd7c1bf481c7a7` | `sys_ux_macroponent` | Portal App Shell (Deprecated) | the same three fields, portal experiences. Exported apps use this id. | [SHARE] [PDI] |
| `1e3d29d9ff9c321033b2ffffffffffa2` | `sys_ux_macroponent` | Portal App Shell | the same three fields. Scope `sn_app_shell_aw`. The create dialog of UI Builder 30.1.12 writes this id for "Portal App Shell" (test UIBS-11). Test UIBT-13 wrote an experience with this id. It renders and opens in UI Builder. | [PDI] [TEST] |
| `76a83a645b122010b913030a1d81c780` | `sys_ux_macroponent` | UXR Base Experience Shell | the same three fields | [SHARE] [PDI] [TEST] |
| `e341e22cc32e2010ea04a5a1d840dd02` | `sys_ux_macroponent` | Breadcrumb App Shell | `sys_ux_page_registry.root_macroponent` (test UIBS-11) | [TEST] [PDI] |
| `9d9670b0c30320109fe6a0f89d40dd97` | `sys_ux_macroponent` | Header App Shell | `sys_ux_page_registry.root_macroponent` (test UIBS-11) | [TEST] [PDI] |
| `c86a62e2c7022010099a308dc7c26022` | `sys_ux_app` | Unified Navigation app shell | `sys_ux_page_registry.parent_app` | [TEST] [PDI] |
| `c4b650c2c702201072b211d4d8c260a4` | `sys_ux_app` | UXR Base Unified App | `sys_ux_page_registry.parent_app`. A business rule writes it for the UXR Base Experience Shell (section 18.8). On a Table API insert the platform also wrote it for both portal shells (test UIBT-13). | [PDI] [TEST] |
| `a094b3d2773210106e224a2a69106123` | `sys_ux_macroponent_type` | `shared-page` | `sys_ux_macroponent.associated_types` of a page that more than one experience uses | [PDI] |
| `afb4e3e173322010f0ca1e666bf6a726` | `sys_ux_experience_category` | Workspace | `sys_ux_registry_m2m_category.experience_category` | [TEST] [PDI] |
| `b9eb8a1b873303002941b53046cb1234` | `sys_security_type` | `ux_route` | `sys_security_acl.type` | [TEST] [PDI] |
| `6d9c40e9531210101cb3ddeeff7b12f6` | `sys_security_type` | `ux_data_broker` | `sys_security_acl.type` | [PDI] [SHARE] |
| `b9eb8a1b873303002941b53046cb0b18` | `sys_security_type` | `ux_page` | `sys_security_acl.type` | [PDI] |
| `8536f54bc713330072b211d4d8c26080` | `sys_user_role` | `canvas_user` | `sys_security_acl_role.sys_user_role` | [TEST] [PDI] |
| `5832fd4d53c31010e6bcddeeff7b12db` | no table. It is a constant in the code of UI Builder and in the script include `sn_uibtk_api.ComponentBuilderMetadata` (read-only cases UIBT-135 and UIBT-136). No row has this sys_id in `sys_metadata` or in the other tables tried. | default layout template of a container | `layout.default.templateId` | [TEST] [PDI] |
| `d356d14b6e293a3020a244b63d278d8f` | `sys_ux_macroponent` | Container | `composition[].definition.id` | [SHARE] [PDI] |
| `1f6e0643eca7a637e36bd7833549ec9e` | `sys_ux_macroponent` | Heading | `composition[].definition.id` | [SHARE] [PDI] |
| `d37ce8abca89d02905fed903c8e34d8e` | `sys_ux_macroponent` | Button | `composition[].definition.id` | [SHARE] [PDI] |
| `4335ba6dca80378f7ba7a67cd6667bec` | `sys_ux_macroponent` | Stylized text | `composition[].definition.id` | [SHARE] [PDI] |
| `b997a84053021010cbc2ddeeff7b1228` | `sys_ux_data_broker_composite` | Look up multiple records | `data[].definition.id` | [SHARE] [PDI] |
| `9664d48053461010cbc2ddeeff7b128e` | `sys_ux_data_broker_composite` | Look up a single record | `data[].definition.id` | [SHARE] [PDI] |
| `9b4b978353211010cbc2ddeeff7b1245` | `sys_ux_data_broker_graphql` | Update Record | `data[].definition.id` | [SHARE] [PDI] |
| `beda4252770300108d070d74c810618f` | `sys_ux_data_broker_graphql` | Create Record | `data[].definition.id` | [SHARE] [PDI] |
| `32408b42ff7a10109046e490703bf176` | `sys_ux_event` | `sn_uxf.MACROPONENT_STATE_UPDATE_REQUESTED` | event target that sets client state | [SHARE] [PDI] |
| `8b82bf18e5276c8e423b6e4e0889b463` | `sys_ux_event` | `sn_canvas_core.NAV_ITEM_SELECTED` | screen event mapping target | [SHARE] [PDI] |
| `882eed4091382d3a41f1bb3f382ae089` | `sys_ux_event` | `sn_canvas_core.MODAL_SELECTED` | screen event mapping target | [SHARE] [PDI] |
| `360935e9534723003eddddeeff7b127d` | `sys_declarative_action_model_definition` | Form | `sys_declarative_action_assignment.model` | [PDI] |
| `c3547169534723003eddddeeff7b126c` | `sys_declarative_action_model_definition` | List | `sys_declarative_action_assignment.model` | [PDI] |
| `035d270073151010c342d5fdbdf6a715` | `sys_declarative_action_model_definition` | Evam | `sys_declarative_action_assignment.model` | [PDI] [GH] |
| `d305c0a873601010a0a79329faf6a7cb` | `sys_ux_list_menu_config` | Default | default `listConfigId` value of `Workspace()` | [SDK] [PDI] |
| `163a913b532c0110aab9ddeeff7b1241` | `sys_ux_macroponent` | Dashboards | `sys_ux_screen.macroponent` of the workspace home page. It takes the prop `sysId` (test UIBT-55). | [SDK] [PDI] [TEST] |
| `2c08111d0fc21010036a83fa68767ef6` | `sys_ux_macroponent` | List | `sys_ux_screen.macroponent` of the workspace list page | [SDK] [PDI] |
| `8515f3e853031010ffa5ddeeff7b1297` | `sys_ux_macroponent` | Simple List | `sys_ux_screen.macroponent` of the simple list page | [SDK] [PDI] |
| `a309795273230010fd843c78caf6a724` | `sys_ux_theme` | Default | `sys_ux_theme.parent` | [GH] [PDI] |
| `c012213bc39b10101d590cf06e40dd32` | `sys_ux_theme` | Base Agent Workspace theme | `sys_ux_theme.parent` | [GH] [PDI] |
| `31bf91ae07203010e03948f78ad30095` | `sys_ux_theme` | Polaris | `m2m_theme_style.theme`, `sys_ux_theme.parent` | [SHARE] [PDI] |

These cautions apply.

- The Stylized text id has a second proof. A builder-made page in the Cafeteria app holds the same id for a node that the author added from the toolbox. [GH]
- The id `2c08111d0fc21010036a83fa68767ef6` (List) also shows inside event names. A copy of the List page template dispatches `sn_uib_base_aw.NAV_ITEM_SELECTED_RELAY_2c08111d0fc21010036a83fa68767ef6`. The copy has another sys_id, but the event name keeps the id of the template. [GH]
- The record `c276387cc331101080d6d3658940ddd2` shows as "Agent Workspace App Shell" in 2022 files. It shows as "Workspace App Shell" in later files. The name changed and the sys_id stayed. [SHARE] So match by sys_id and never by name.
- The name of the shell `b66bf1075b31101016fd7c1bf481c7a7` ends in "(Deprecated)" on the PDI. [PDI] Test UIBT-13 wrote one experience for each of three shells: Portal App Shell, Portal App Shell (Deprecated) and UXR Base Experience Shell. All three render and open in UI Builder. [TEST] For a new portal experience, write the Portal App Shell id `1e3d29d9ff9c321033b2ffffffffffa2`.
- A fourth shell exists: "UXR Blank AppShell (DEPRECATED)", `fee17a0f5b130010b913cbd59b81c7c2`. Do not write it. A business rule on `sys_ux_page_registry` replaces it with the UXR Base Experience Shell on insert. [PDI]
- **What Create > Experience writes for each shell (tests B1-16 and UIBS-11).** [TEST] The dialog of UI Builder 30.1.12 lists exactly five shells. For each one the builder writes this pair on `sys_ux_page_registry`. The sweep read the rows; it opened no page of the four other shells at run time.

    | Shell in the dialog | `root_macroponent` | `parent_app` |
    |---|---|---|
    | Workspace App Shell | `c276387cc331101080d6d3658940ddd2` | `c86a62e2c7022010099a308dc7c26022` |
    | Breadcrumb App Shell | `e341e22cc32e2010ea04a5a1d840dd02` | `c86a62e2c7022010099a308dc7c26022` |
    | Header App Shell | `9d9670b0c30320109fe6a0f89d40dd97` | `c4b650c2c702201072b211d4d8c260a4` |
    | Portal App Shell | `1e3d29d9ff9c321033b2ffffffffffa2` | `c4b650c2c702201072b211d4d8c260a4` |
    | UXR Base Experience Shell | `76a83a645b122010b913030a1d81c780` | `c86a62e2c7022010099a308dc7c26022` |

- The Page Template row has `sys_ux_macroponent.category` = `component`, not `page`. [PDI] Only the new page row gets `page`.
- All ids in the table that carry the tag [PDI] were read again on dev435256 for this check. Each one exists with the name shown. [PDI]
- A full transpiler needs this table for every component in the toolbox. Chapter 7 holds the list that we have. It is not complete. Section 18.12 counts this as an open question.

A component id is only half of what the model needs. It also needs each component's property names, value forms and event names. The fields `sys_ux_macroponent.props` and `sys_ux_macroponent.dispatched_events` of the component row hold them. [PDI] The Flow Designer prompt solved the same need with a full catalogue in an appendix. The same idea fits here: build a component catalogue from the PDI and put it in the prompt.

## 18.6 Minimal record sets

Each set below lists rows in creation order. The order matters to a generator, because a later row holds the sys_id of an earlier row. The order does not matter to the instance. Real update set files have no dependency order. [SHARE] A file with child rows before their parents previewed clean and committed (section 18.2.1). [TEST]

Each field table has a column "Set by". It says who must give the value:

- **G** = the generator must write it.
- **D** = the dictionary default is the same value. Write it anyway. This is a need, not a caution: an update set commit applies no dictionary default (test UIBT-104). [TEST] A boolean with no element reads `false`. Without `active` on the registry row the experience shows "Page not found". Test UIBT-F2 confirmed the statement on `sys_security_acl`: `active` and `admin_overrides` stayed `false` when the payload left them out. [TEST] One field looked like an exception on the Share imports of 2026-11-28: `sys_security_acl.decision_type` = `allow` with no element in the payload. It is not an exception. The commit stores the field empty. The script action "Update ACL default decision_type" sets `allow` about 10 seconds later (test UIBT-F2, section 18.8.1). [TEST] So always write `decision_type`, `active` and `admin_overrides` on an ACL row. `sys_app.license_model` = `none` also came with no element. Nobody has looked into that field. [UNSURE] The need of mark D is a need on the update set path. A Fluent install applies the dictionary defaults: `sys_ux_page_registry.active` and the two ACL flags read `true` with no element in the built file (test UIBT-226). [TEST]
- **R** = a business rule fills it on an interactive save. The generator must write it too. Section 18.8 explains why.

Every row also needs the metadata fields of section 18.7.1. The tables below leave them out.

Sets A and B together are now proven as one import. The 10 rows of section 18.2.1 are set A plus set B without the `sys_uib_screen_test_values` row. They loaded, ran and opened in UI Builder. [TEST] Set C is now imported as an update set file too (test UIBT-23-XML). [TEST] Sets E and F work when the rows go in through the Table API (tests UIBT-50 to UIBT-58 and UIBT-58b). [TEST] Set G1 with a logo works through the Table API in an experience with an empty `parent_app` (test UIBT-63). [TEST]
These sets also work as update set XML. [TEST] Test UIBT-107 imported four files: the dashboard rows of set E, the List-model action chain of set F, an EVAM page, and set G1 with its logo. Each previewed with 0 problems, committed and worked. Test UIBT-114 imported the Form-model action chain of set F. Tests UIBT-108 and UIBT-111 imported transform data brokers with their ACLs (set D). [TEST]
Two warnings come from these imports. A commit does not compute `sys_declarative_action_assignment.specificity`, and an empty value breaks every form of that table (section 18.6.6). A commit makes none of the helper rows of an action (section 18.8.1). [TEST] A Fluent install does not compute `specificity` either, and it makes no helper row (test UIBT-226). [TEST]
Not imported as files: the list menu rows of set E and the themes of set G other than G1. [UNSURE]

The mark **R** depends on the write path. A Table API insert runs the business rules, so the platform fills the R fields and makes some helper rows itself. An update set commit and a Fluent install run no such rule (tests UIBT-104 and UIBT-226). Section 18.8.1 compares the three paths. [TEST]

A Table API insert also changes the text of JSON fields. It stores every JSON field of `sys_ux_macroponent`, and `sys_ux_screen.event_mappings`, again with sorted keys and an indent of four spaces. The content stays the same. So a check must compare parsed JSON, not text. [TEST]

![Record sets and the references between them, with two tested rules for the registry row and the write paths of the route ACL pair](../diagrams/ch18-creation-order.svg)

### 18.6.1 Set A: an empty experience

Source: the rows that UI Builder wrote when we used **Create > Experience**. [TEST] We chose App shell UI = Workspace App Shell, Roles = `canvas_user`, Landing path = `home`.

![The Create experience dialog in UI Builder](../images/10-create-experience-dialog.jpg)

UI Builder wrote four rows on create. It wrote two more rows when we first opened the experience. [TEST]

**Row 1: `sys_ux_app_config`**

| Field | Value in our test | Set by |
|---|---|---|
| `sys_ux_app_config.name` | `UIBM UIB Scoped` | G |
| `sys_ux_app_config.landing_path` | `home` | G |
| `sys_ux_app_config.active` | `true` | G |
| `sys_ux_app_config.disable_auto_reflow` | `false` | D |
| `sys_ux_app_config.encode_query_string` | `false` | D |

The landing path is a `sys_ux_app_route.route_type` value. [GH] One Share file of 2023 stores a full path there, `now/kanban-board-project/home`. [SHARE] Test UIBT-138 tested that form on a new experience. It does not work. [TEST] With `landing_path` = `now/uibm-t138/page2`, the URL `/now/uibm-t138` went to `/now/uibm-t138/now/uibm-t138/page2` and showed "Page not found". The platform appends the value to the experience path as a route. An empty `landing_path` gives a blank page. So `landing_path` must hold the route only. The Share experience itself was committed unchanged on 2026-11-28 and rendered at its full URL `/now/kanban-board-project/home`. Its bare URL was not reported as opened. So the form may have worked in 2023. That is a change over time that we cannot test. [UNSURE] A reader accepts the old value. A writer writes the `route_type`.

**Row 2: `sys_ux_page_registry`**

| Field | Value in our test | Set by |
|---|---|---|
| `sys_ux_page_registry.title` | `UIBM UIB Scoped` | G |
| `sys_ux_page_registry.path` | `uibm-uib-scoped` | G |
| `sys_ux_page_registry.active` | `true` | G |
| `sys_ux_page_registry.admin_panel` | sys_id of row 1 | G |
| `sys_ux_page_registry.admin_panel_table` | `sys_ux_app_config` | G |
| `sys_ux_page_registry.root_macroponent` | `c276387cc331101080d6d3658940ddd2` | G |
| `sys_ux_page_registry.parent_app` | `c86a62e2c7022010099a308dc7c26022` | G |

Notes:

- `path` holds no URL prefix. The prefix comes from the scope. [TEST]
- Without the `admin_panel` reference, the experience does not show in UI Builder. [VID Akpc0xarW6s 18:19]
- The shell in `root_macroponent` cannot change after the first save. [VID Akpc0xarW6s 21:54] A business rule named "Prevent app shell ui update" runs before update on this table. It stops the update when `root_macroponent` changes and `admin_panel_table` is `sys_ux_app_config`. Its message is: `Cannot update field "App Shell UI" when "Admin panel" contains a UX App Configuration`. [PDI] Test UIBT-63 confirms it. A Table API PATCH of `root_macroponent` got HTTP 403 with this message, and the row did not change. [TEST] So choose the shell before the insert.
- One app config can serve only one registry row. The business rule "Disallow >1 page registries per UX App" stops a second one. [PDI] Test UIBT-138 tested this rule. [TEST]

**Guard rules on the registry row, tested (test UIBT-138).** [TEST]

| Rule | Case | Answer of the Table API |
|---|---|---|
| "Disallow >1 page registries per UX App" | a second `sys_ux_page_registry` row with the `admin_panel` of an existing experience | HTTP 403. The answer names the business rule. Nothing is stored. |
| "Check base url path depth" | `path` with 2 parts | 201 |
| "Check base url path depth" | `path` with 3, 4, 5 or 6 parts | HTTP 403 |
| (no rule) | both `root_macroponent` and `page` set | Stored. `root_macroponent` wins at run time. |

- So: one registry row for each app config; a `path` of at most 2 parts; `root_macroponent` decides the shell.
- An update set commit runs neither rule (test UIBT-201). [TEST] A second registry for one app config is stored, and both paths open the same app config. A 3-part path is stored, and the experience gives "Page not found". So a generator checks both rules itself before it writes XML. [TEST]
- `sys_ux_app_config.default_route_type` and `prefetch_limits` are stored and sent to the client. They showed no effect. Leave them empty.
- A portal experience in the Share files has an empty `parent_app`. [SHARE] On dev435256 a Table API insert filled an empty `parent_app` with the UXR Base Unified App (`c4b650c2c702201072b211d4d8c260a4`). It did so for both portal shells, not only for the UXR Base Experience Shell (tests UIBT-13 and UIBT-10). [TEST] Test UIBT-63 saw the same fill for the Workspace App Shell. [TEST] The business rule is "Enforce default parent app on creation" (section 18.8). It runs before insert only. A later PATCH to an empty value stays empty. [TEST] With the UXR Base Unified App as parent, the page is served outside the Unified Navigation frame. That app has no theme, so the page has no styles at all. [TEST] So a generator must always send `parent_app`. A Workspace App Shell experience with an empty `parent_app` is still served inside the Unified Navigation frame. We saw this on "UIBM T63 Experience" and on the stock "PA New Model Experience". [TEST] Section 18.6.7 shows what the parent app does to the theme. A Portal App Shell (Deprecated) experience with an empty `parent_app` loaded with its theme and its logo (test UIBT-63 on UI Builder 30.1.12 on dev435256). [TEST] It loads every time: 51 of 51 hard reloads rendered, and 0 were blank (test UPGRADE-TEST, part 4). A copy with a parent app also rendered 51 of 51 times. [TEST] The test ran as `admin` only, with a warm cache, on a page with one text component. One speaker says that such an experience can show a blank page on refresh. [VID 2EV9klT590g 9:36] A forum post relays the problem record PRB1625935 with the same fault on about 2 loads in 10. [COMM] The video and the problem record may be out of date. Chapter 16, section 16.9.6, has the detail. A commit does not run "Enforce default parent app on creation": an empty `parent_app` in a file stays empty (test UIBT-107). [TEST]

**Row 3: `sys_security_acl`** (the route ACL)

| Field | Value in our test | Set by |
|---|---|---|
| `sys_security_acl.name` | `x.906694.uibm-uib-scoped.*` (Global test: `now.uibm-uib-global.*`) | G |
| `sys_security_acl.type` | `b9eb8a1b873303002941b53046cb1234` (`ux_route`) | G |
| `sys_security_acl.operation` | `read` | G |
| `sys_security_acl.active` | `true` | G |
| `sys_security_acl.admin_overrides` | `true` | G |
| `sys_security_acl.advanced` | `false` | G |
| `sys_security_acl.decision_type` | `allow`. Always write it: a commit stores it empty, and a script action then sets `allow` (test UIBT-F2) | G |
| `sys_security_acl.local_or_existing` | `Existing` | G |

**Row 4: `sys_security_acl_role`**

| Field | Value in our test | Set by |
|---|---|---|
| `sys_security_acl_role.sys_security_acl` | sys_id of row 3 | G |
| `sys_security_acl_role.sys_user_role` | `8536f54bc713330072b211d4d8c26080` (`canvas_user`) | G |

Its `sys_name` was `x.906694.uibm-uib-scoped.*.canvas_user`. That is the ACL name, a dot, and the role name. [TEST]

The Cafeteria app holds the same pair of rows from a real UI Builder create step. Its ACL is `x.1183263.cafteria-management-workspace.*` with the role `canvas_user`. The user `system` created both rows two to three seconds after the experience. One value differs: `sys_security_acl.local_or_existing` is `Local` there and `Existing` in our test. [GH] [TEST] Chapter 15 shows that both values and an empty field occur on working ACLs of the PDI. [PDI]

`Workspace()` and `Record()` do not make this ACL pair. [TEST] So a generator that writes the registry row must write rows 3 and 4 itself.

The write path matters for these two rows. The Table API refuses the insert of both rows with HTTP 403. That insert needs the elevated role `security_admin`. An update set commit accepts both rows with no elevated role. Test UIBT-23-XML imported the pair `now.uibm-t23x.*` and `canvas_user` that way. UI Builder then showed "Roles: canvas_user" for the experience. [TEST] Without the pair, UI Builder shows "Roles: No roles found", and `admin` still gets the page. [TEST] Test UIBT-09 tested access by users who are not admins. [TEST] Without the pair, the page is NOT open to every logged-in user. Two `ux_route` ACLs with the name `*` decide then. The user needs `canvas_user`, `delegated_developer`, `sn_app_eng_studio.admin` or `sn_app_eng_studio.user`. With the pair, the user needs a role of the pair, and `canvas_user` alone is not enough. The pair also works with a custom role that comes in by the same update set. Section 18.7.8 has the rules.
Tests UIBT-106 and UIBT-112 add two points. [TEST] In an `x_` scope the ACL name must start with `x.<company code>.`. A `now.<path>.*` ACL there is ignored, and the page is then open to every user with `canvas_user`. And the pair protects the view only: a refused page still runs its data resources (section 18.7.8).

**Rows 5 and 6: `sys_ux_page_property`** (`chrome_header` and `chrome_footer`)

| Field | Value in our test | Set by |
|---|---|---|
| `sys_ux_page_property.page` | sys_id of row 2 | G |
| `sys_ux_page_property.name` | `chrome_header` or `chrome_footer` | G |
| `sys_ux_page_property.type` | `json` | G |
| `sys_ux_page_property.value` | the JSON below | G |
| `sys_ux_page_property.order` | `1000` | G |
| `sys_ux_page_property.required_translations` | `[ ]` | G |
| `sys_ux_page_property.unique_name` | `x_906694_tt10.<row 2 sys_id>.root.global.chrome_header` | R |
| `sys_ux_page_property.sys_domain` | `global` | G |
| `sys_ux_page_property.sys_domain_path` | `global` | G |

```json
{
  "privatePage": {
    "userPrefsEnabled": false,
    "searchEnabled": false,
    "currentScreenLinkConfiguration": {},
    "globalTools": { "collapsingMenuId": 0, "primaryItems": [], "secondaryItems": [] }
  },
  "publicPage": { "menuEnabled": false, "searchEnabled": false, "logoRoute": {}, "actionButtons": [] }
}
```

```json
{
  "public_page": {
    "enable_footer_topbar": false,
    "footer_topbar_options": {},
    "enable_footer_bar": false,
    "footer_bar_options": {}
  }
}
```

The first block is `chrome_header`. The second block is `chrome_footer`. [TEST] `Workspace()` writes the same two values. [SDK]

A portal `chrome_header` can hold one more value type, `AUTH_ROUTE_BINDING`. It is the `value` of a header item of type `navigation`. [GH] The grammar in Chapter 4 does not list it, because it does not occur in macroponent JSON. Its shape is:

```json
{"type":"AUTH_ROUTE_BINDING","binding":{"address":["logout"],"params":{"reload":true},"default":"/logout.do"}}
```

The one entry of `address` is a key of `sys_ux_page_registry.auth_routes`. All files that we read use the key `logout` with these `params` and this `default`. [GH] Chapter 3 explains `auth_routes`.

Are rows 5 and 6 needed? Two Share experiences ship no page property at all. [SHARE] But UI Builder adds the two rows by itself when someone opens an experience that lacks them. It writes them into the application that is selected at that moment. [TEST] So a generator should write them. Then the builder has nothing to add in a wrong scope. The import tests confirm this. The imported sets held both rows, and UI Builder wrote nothing when it opened those experiences. [TEST]

A value with type `string` in place of `json` did not render for `chrome_toolbar`. [VID z27BOcWKqQM 6:31] Write `json` for every JSON value.

Test UIBT-10 changed the values of `chrome_header` and `chrome_footer`. The changed values act on portal shells only. On Portal App Shell (Deprecated) the search box, the user menu items and the footer rendered. Under Workspace App Shell nothing visible changed. [TEST] The insert filled `sys_ux_page_property.required_translations` from the labels of the form `{"translatable":true,"message":...}`. [TEST]

**What set A does not give.** The experience has no page. On UI Builder 30.1.12 its URL redirects to the landing path and shows "Page not found" (tests UIBT-01 and UIBT-03). [TEST] The text "No content available." is what an empty page shows. A page is empty when its route exists and its `composition` is empty or `[]` (test UIBT-04). [TEST] The experience is not in the Workspaces menu, because that needs a `sys_ux_registry_m2m_category` row. [VID Y8gfGxmj-zM 10:34] The create dialog does not make that row. [TEST] A user may also need to log in again before the menu shows a new entry. [VID rYC-uvFaa_8 32:43] Test UIBT-11 saw it. [TEST] The test wrote the one row. The Workspaces menu of the running session did not list the experience, also 6 hours later. A new session listed it, and no row was changed. So the one `sys_ux_registry_m2m_category` row is enough. Test UIBT-143 saw another result: a new row showed after one page reload in the running session, twice. [TEST] So a reload was enough in two tests (UIBT-143 and PV110-T7) and not in two others (UIBT-11, and PV110-T7 in round 2). The cause is not known. [UNSURE] The menu also filters by route access: a user with fewer roles saw fewer workspaces. A cache flush for a running session is not tested. [UNSURE]

Tests UIBT-01 and UIBT-03 wrote set A through the Table API, in Global and in the named global app. The rows equal the rows that UI Builder made, apart from names and ids. UI Builder opens both experiences. [TEST]

### 18.6.2 Set B: a page with one variant

Source: the rows that UI Builder wrote for **Create new page > Create from scratch**. [TEST] The page name was "Home". It had no URL parameters. The variant name was "Home default".

![Pages and variants of an experience in UI Builder](../images/03-experience-pages-variants.jpg)

UI Builder wrote five rows. [TEST]

**Row 1: `sys_ux_screen_type`**

| Field | Value in our test | Set by |
|---|---|---|
| `sys_ux_screen_type.name` | `Home` | G |

**Row 2: `sys_ux_app_route`**

| Field | Value in our test | Set by |
|---|---|---|
| `sys_ux_app_route.name` | `Home` | G |
| `sys_ux_app_route.route_type` | `home` | G |
| `sys_ux_app_route.app_config` | sys_id of the app config | G |
| `sys_ux_app_route.screen_type` | sys_id of row 1 | G |
| `sys_ux_app_route.parent_macroponent` | `c276387cc331101080d6d3658940ddd2` | G |
| `sys_ux_app_route.order` | `0` | G |
| `sys_ux_app_route.interoperable` | `false` | D |
| `sys_ux_app_route.fields` | empty in our test. Comma list of required URL parameters, for example `table,sysId`. [GH] | G |
| `sys_ux_app_route.optional_parameters` | empty in our test. Comma list of optional URL parameters. [GH] | G |
| `sys_ux_app_route.parent_macroponent_composition_element_id` | empty for a top-level page. For a nested page it is the `elementId` of the viewport in the parent page. [SHARE] | G |

**Row 3: `sys_ux_macroponent`** (the page)

| Field | Value in our test | Set by |
|---|---|---|
| `sys_ux_macroponent.name` | `Home default` | G |
| `sys_ux_macroponent.category` | `page` | G |
| `sys_ux_macroponent.extends` | `19be392623033300f4b4c50947bf65ba` | G |
| `sys_ux_macroponent.schema_version` | `1.0.0` | G |
| `sys_ux_macroponent.props` | `[]` | G |
| `sys_ux_macroponent.required_translations` | `[]` | G |
| `sys_ux_macroponent.layout` | the JSON below | G |
| `sys_ux_macroponent.form_factors` | `{"custom_ff_1":{"max-width":640,"reference":"macroponent"}}` | G |
| `sys_ux_macroponent.keyboard_shortcuts` | `{}` | D |
| `sys_ux_macroponent.style_config` | `{}` | D |
| `sys_ux_macroponent.disable_auto_reflow` | `false` | D |

```json
{
  "default": {
    "children": null,
    "items": [],
    "root": null,
    "rules": null,
    "styles": { "flex-direction": "column" },
    "templateId": "5832fd4d53c31010e6bcddeeff7b12db",
    "type": "flex"
  },
  "queries": [
    {
      "layout": {
        "items": [],
        "styles": { "flex-direction": "column", "height": "auto", "min-width": null },
        "type": "flex"
      },
      "queryId": "custom_ff_1"
    }
  ],
  "version": "3.1.0"
}
```

The fields `composition`, `data`, `state_properties` and `internal_event_mappings` had no value in this row. [TEST] We did not press Save in that test. In the import test, the first Save wrote `[]` to `data`, `state_properties` and `bundles`. It wrote `{}` to `internal_event_mappings` (section 18.2.1). [TEST] Saved pages in real exports hold `[]` in `data` and `{}` or `{ }` in `internal_event_mappings`. [GH] [SHARE]

The import tests give the layout rules for a generated page. [TEST]

- The key `"version": "3.1.0"` is needed. Without it the page is blank at runtime, and the editor opens in "Update layout" mode.
- The style `"flex-direction": "column"` on `default` makes the content stack. Without it a heading was a row item of 180 pixels.
- `templateId`, `queries` and the keys with the value `null` are not needed to render or to open in the editor.
- The smallest layout that worked is `{"default": {"items": [{"element_id": "heading_1"}], "type": "flex"}, "version": "3.1.0"}`.
- An empty `layout` field renders, but the editor canvas then shows an empty page. Older exports have no `form_factors`, `style_config` or `disable_auto_reflow` field, and those pages work on their instances. [SHARE]

The `queries` part and `form_factors` belong together. `queryId` names a key of `form_factors`. [SHARE] We chose "Build responsive" in the create dialog. [TEST] It is likely that this choice writes these two parts. We did not capture what the other choice writes. [UNSURE] A speaker says that responsive pages and reflow pages are two different technologies. The author fixes the choice when the page is created. [VID WdDIT1QM7JM 11:18] So a generated page must use one of them from the start.

A GitLab repository shows a page with two entries in `form_factors`: [GH]

```json
{
  "custom_ff_1": { "max-width": 640, "reference": "macroponent" },
  "custom_ff_2": { "max-width": 320, "reference": "macroponent" }
}
```

Each key is a `queryId`. The page row uses the same key in three places. The first is `layout.queries[]`. The second is a property value of the type `CLIENT_RESPONSIVE_QUERY`. The third is a `queries` list inside node styles. [GH] Section 18.6.3 shows the property value form. No source shows a second value for `reference`. [UNSURE]

The Cafeteria app shows a second form of the new page row. Its author made the pages in UI Builder in 2024. [GH]

| Field | Our test page | Cafeteria new page |
|---|---|---|
| `sys_ux_macroponent.form_factors` | `{"custom_ff_1":{...}}` | `{}` |
| `sys_ux_macroponent.layout` on create | the JSON above, `version` = `3.1.0` | empty |
| `sys_ux_macroponent.layout` after the first save with content | not captured | no `queries` key, `version` = `3.0.0` |
| `sys_ux_macroponent.composition`, `data`, `internal_event_mappings` on create | no value | empty strings |
| `sys_ux_macroponent.data` and `internal_event_mappings` after the first save | not captured | `[]` and `{}` |

The repository does not say which choice the author made in the create dialog. So we cannot say that the second column is the "Build without responsive" form. [UNSURE] Both forms come from working pages. A generator can write either. It must not mix them: a page with `queries` needs the matching keys in `form_factors`.

**Row 4: `sys_ux_screen`** (the variant)

| Field | Value in our test | Set by |
|---|---|---|
| `sys_ux_screen.name` | `Home default` | G |
| `sys_ux_screen.screen_type` | sys_id of row 1 | G |
| `sys_ux_screen.app_config` | sys_id of the app config | G |
| `sys_ux_screen.macroponent` | sys_id of row 3 | G |
| `sys_ux_screen.parent_macroponent` | `c276387cc331101080d6d3658940ddd2` | G |
| `sys_ux_screen.order` | `0` | G |
| `sys_ux_screen.active` | `true` | G |
| `sys_ux_screen.disable_auto_reflow` | `true` | G |
| `sys_ux_screen.disable_interoperable` | `false` | D |
| `sys_ux_screen.macroponent_config` | the JSON below | G |
| `sys_ux_screen.required_translations` | `[ ]` | G |
| `sys_ux_screen.sys_domain` | `global` | G |
| `sys_ux_screen.sys_domain_path` | `/` | G |
| `sys_ux_screen.screen_condition` | empty. An encoded query over route parameters for a conditional variant. [GH] | G |
| `sys_ux_screen.event_mappings` | empty in our test. `[ ]` in 18 of 57 Share screens. [SHARE] | G |

```json
{
  "bare": { "type": "JSON_LITERAL", "value": true },
  "headerLevel": { "type": "JSON_LITERAL", "value": "1" },
  "headingOnlyVisibleToScreenReaders": { "type": "JSON_LITERAL", "value": false },
  "interceptNotifications": { "type": "JSON_LITERAL", "value": false },
  "label": { "type": "JSON_LITERAL", "value": "" },
  "propagateNotifications": { "type": "JSON_LITERAL", "value": false },
  "scrollable": { "type": "JSON_LITERAL", "value": "y" }
}
```

Our test wrote `label` as a `JSON_LITERAL` with an empty string. [TEST] `Workspace()` and most Share screens write it as a `TRANSLATION_LITERAL` with `{"code":null,"comment":"","message":""}`. [SDK] [SHARE] Both forms exist on working pages.

Note the two different values of `disable_auto_reflow`. The screen has `true` and the macroponent has `false`. [TEST] Test UIBS-03 confirmed this for a page made with "Build responsive". A page made with "Build without responsive" has `false` on the screen too. So the screen field stores the answer to the responsive question, together with `form_factors` and `layout.version`. [TEST]
When the page has a modal that must keep its rows on a phone, write `true` on the macroponent too (chapter 7, section 7.6.8). [TEST AD2027]

**Row 5: `sys_uib_screen_test_values`**

| Field | Value in our test | Set by |
|---|---|---|
| `sys_uib_screen_test_values.screen` | sys_id of row 4 | G |

The row held no `macroponent_config` value. [TEST] This table stores the preview values of the editor. Share files have between 0 and 2 such rows per screen. [SHARE] UI Builder does not need the row. The editor opened an imported page that had none. The first Save then inserted one row with `macroponent` = the page, an empty `screen` and `macroponent_config` = `{}`. [TEST] So a generator can leave this row out. Writing the row does not stop that insert. In test UIBT-04 the set B row with `screen` set existed, and the first Save still inserted its own row with `macroponent` set. [TEST] The same Save wrote `[]` to `sys_ux_macroponent.bundles` and to `sys_ux_screen.event_mappings`. [TEST]

**The rule of the two parents.** The route and the screen both carry `app_config` and `parent_macroponent`. For a top-level page they must agree. A screen or route that still points at another app config keeps showing the other experience's page. [VID T4s4rCz5iVw 6:55]

The rule is looser for a nested page. A nested page is a page that shows inside a viewport of another page. Its route must name the parent page: `sys_ux_app_route.parent_macroponent` = the parent page, and `sys_ux_app_route.parent_macroponent_composition_element_id` = the viewport. The route decides. [TEST]

**Both forms of `sys_ux_screen.parent_macroponent` work for a sub-page.** Test UIBT-117 proved it. [TEST]

| Form | `sys_ux_screen.parent_macroponent` | Who writes it | Result |
|---|---|---|---|
| 1 | The parent page | UI Builder (test B1-15) | Loads into the viewport |
| 2 | The app shell | Test UIBT-12; the store rows of Service Operations Workspace | Loads into the viewport |

- Both forms load with the same handler, in hand-made pages and in the pages that UI Builder made. The screen field made no difference at runtime. [TEST]
- Write form 1, because it is what the builder writes.
- A route with an empty `parent_macroponent`, or with a sys_id that no `sys_ux_macroponent` row has, shows nothing in the viewport `contextual_sidebar`. [TEST] The same holds for `modalContainerViewport` (test UIBT-205). [TEST] With two routes of one `route_type`, the modal uses the nested route, and the URL uses the plain route. An empty `sys_ux_interoperable_route.alias_route` makes a shared page reachable by the `route_type` of its source route. A `sys_ux_dependent_route` row had no visible effect (test UIBT-205). [TEST]
- A sub-page takes `params` from the load handler and from the URL (`/params/word/<value>`). The sub-page route needs the name in `sys_ux_app_route.optional_parameters`. Viewports nest. [TEST]
- A page of a page collection is not a top-level URL. Its route has no `app_config`, and the URL gives "Page not found". It needs `sys_ux_app_route.extension_point` (section 18.11, point 97). [TEST]

**Correction to test UIBT-12.** An older text of this section said that the URL `/home/sub/child` loads the child into the viewport with no load handler. That reading was wrong. [TEST] The URL `/<parent route>/sub/<child route>` opens the child as its own full-size screen, a sub-tab of the shell. The shell hides the parent, with a size of 0 by 0. A sub-page route also opens alone as `/now/<path>/<child route>` (test UIBT-117). [TEST]
A child shows inside the viewport of its parent only after a handler fires `sn_uxf.MACROPONENT_VIEWPORT_LOAD_REQUESTED`. In test UIBT-12 a `MACROPONENT_READY` handler did this. [TEST] The payload of the handler has these keys.

```json
{ "viewportElementId": "viewport_1", "route": "subc", "fields": null, "params": { "word": "fromhandler" } }
```

**A second variant** adds one `sys_ux_screen` row and one `sys_ux_macroponent` row. [VID PSeTXiMq84c 0:01] UI Builder also adds one `sys_uib_screen_test_values` row for it. The Cafeteria app shows all three rows with the same time stamp. [GH] The variant makes no new route and no new screen collection. A delete of a variant in UI Builder deletes the same three rows. The route and the screen collection stay. [GH] Give each variant its own `order`. Speakers say that the lowest order wins, and negative numbers are allowed. [VID ws0r7SJjJvg 2:42] Real exports agree: authors put their variants at orders such as `-31` in front of the default at `0`. [GH] Our import tests refine this. A variant whose condition matches beats a variant with no condition at any order. The lowest order wins inside each of the two groups (section 18.7.9). [TEST] Test UIBT-06 confirms it with rows written through the Table API. A second variant had `screen_condition` = `table=incident` and `order` = `-10`. It showed for an incident, and the default variant showed for a problem. [TEST] An audience on a variant is one `sys_ux_applicability_m2m_screen` row with `screen`, `applicability`, `order` and `active`. [GH]

The Cafeteria app adds three facts about audiences. [GH]

- `sys_ux_applicability.roles` holds role sys_ids. `sys_ux_applicability.role_names` exists and is empty there.
- `sys_ux_applicability.api_name` is `<scope string>.<name>`. It changed when the author renamed the audience. So it is not a stable key. Name an audience by sys_id.
- Two live variants of one screen collection both have `order` = `0`. Only their audiences tell them apart. The files cannot show which variant a user with both roles gets. [UNSURE]

**Screen conditions have a strict form.** A business rule checks `sys_ux_screen.screen_condition` before insert and update. It splits the text at `^` and `^OR`. Each part must be a name, then `=`, `!=` or `STARTSWITH`, then a value. Name and value may hold only letters, digits, `_`, `.` and `-`. The same rule stops a screen whose `macroponent` equals its `parent_macroponent`. On insert it also stops a duplicate screen. A duplicate has the same `screen_condition`, `screen_type`, `app_config`, `macroponent`, `order`, `active` and `sys_domain`. [PDI]

A second rule, "Detect Circular Dependency", checks `sys_ux_screen.parent_macroponent`. It stops a screen whose parent is the page of another screen in the same screen collection. [PDI]

Speakers add three limits for conditions. A condition can test required URL parameters only, not optional ones. [VID d12QpbiARCs 5:39] The values are case sensitive. [VID d12QpbiARCs 12:13] A condition written with `==` does not work. [VID d12QpbiARCs 3:06] A nested page with no condition shows on every record page. [VID 3V8yWfdAf48 7:30]

**A page that two experiences share** needs the type "Shared page" in `sys_ux_macroponent.associated_types`. [VID SfudBJygD7g 23:16] On the PDI that type is the `sys_ux_macroponent_type` row `a094b3d2773210106e224a2a69106123`, named `shared-page`. Two business rules on `sys_ux_screen` skip pages of this type: the rename rule and the delete rule of section 18.8. [PDI]

### 18.6.3 Set C: a page with content

This set adds five features to set B: components, a data resource, a client state parameter, a client script and an event mapping. A client state parameter is a named value that the page keeps in the browser. An event mapping joins an event of a component to one or more actions.

**Status of this example.** The parts are real. Each JSON part below copies a shape from a real export or from our test. The whole page is assembled by hand. Test UIBT-23 passed for this page on dev435256 on 2026-11-27. [TEST] Test UIBT-23-XML then passed for the same page as an update set file, and test UIBT-80 passed for it as a Fluent app. [TEST] So set C works on all three write paths.

We wrote the records through the Table API only. UI Builder made none of them. [TEST] The experience has the name "UIBM Gen C" and the path `uibm-gen-c`. All JSON parts went in with the content that this section prints. [TEST] The stored text differs: a Table API insert stores each JSON field again with sorted keys and an indent of four spaces. So compare parsed JSON, not text. [TEST] These parts are `composition`, `data`, `state_properties`, `layout`, `form_factors`, `macroponent_config` and the client script.

The page runs. [TEST]

- The runtime URL `/now/uibm-gen-c/home` shows "Clicks: 0" and the button "Count".
- Two clicks gave "Clicks: 2".
- Each click sent a POST to `/api/now/uxf/databroker/exec`. The answer was HTTP 200.
- The console showed no errors.

UI Builder opens the page. [TEST]

- UI Builder asked for no repair, and the console showed no error.
- The content tree shows Body > Heading 1, Button 1.
- The data panel shows the data resource "Look Up Records 1" and the client script "UIBM Count click".
- The client state parameter is `clickCount`, with the type Number and the value 0.
- Button 1 has the event "Button clicked" with two handlers: "Execute - Client script: UIBM Count click" and "REFRESH - Data resource: Look Up Records 1".
- UI Builder wrote nothing when it opened the page. The page row still had `sys_mod_count` = 0. The experience still had two `sys_ux_page_property` rows and one `sys_uib_screen_test_values` row.

![UI Builder with the generated page "UIBM Gen C" open. No one built this page in UI Builder. The content tree shows Heading 1 and Button 1. The data panel shows "Look Up Records 1" and "UIBM Count click". The Events tab of Button 1 shows both handlers.](../images/req-ch18-02.jpg)

![The generated page at the runtime URL `/now/uibm-gen-c/home` after two clicks on "Count". The heading shows "Clicks: 2".](../images/req-ch18-02b.jpg)

The test differed from the printed sets in five points. [TEST]

| # | Deviation | Effect |
|---|---|---|
| a | We did not create the route ACL pair of set A: the `sys_security_acl` row `now.<path>.*` and its `sys_security_acl_role` row with `canvas_user`. The Table API answered 403 "ACL Exception Insert Failed due to security constraints". The insert needs elevated `security_admin`. | `admin` still gets the page. UI Builder shows "Roles: No roles found". A user with only `canvas_user` gets the page too. A user with no role gets "Access Denied" (test UIBT-09). [TEST] |
| b | The record names got the prefix "UIBM". | None seen. |
| c | We wrote `sys_ux_page_property.unique_name` with the scope `global`. | None seen. |
| d | The insert rewrote `sys_ux_macroponent.required_translations`. The entry got the keys `message`, `code` = "" and `comment`. This happens on a Table API write only. It does not happen on a Fluent install (test UIBT-80). | None seen. |
| e | We did not send `sys_domain` and `sys_domain_path`. | The platform applied its defaults. |

Three things stayed untested after test UIBT-23. Test UIBT-23-XML closed two of them. [TEST]

- The page with the route ACL pair. The test could not create the pair without elevated `security_admin`. **Closed.** The pair works when it comes in by update set commit. No elevated role is needed there.
- Access by a user who is not an admin. **Closed** by test UIBT-09. [TEST] "UIBM Gen C" has no route ACL of its own. A user with only `canvas_user` opened it. A user with no role got "Access Denied", and so did a user with only another role. "UIBM T23X" has the pair with `canvas_user`. A user with only `canvas_user` opened it, and a user with no role got "Access Denied".
- Set C as an update set file. The test wrote rows through the Table API, so check I did not run. **Closed.**
- Checks S and N for set C. **Closed** by test UIBT-107. [TEST] Check S: a Save with no edit changed two rows only. The selected node `button_1` got `preset` = `null` and nine default property values. One of them is `tooltipContent` with the message "Enter a label", and that placeholder text went into `required_translations`. `bundles` and `sys_ux_screen.event_mappings` went from empty to `[]`. The Heading node, which nobody selected, did not change. Check N: with the client script row left out, the page renders and the click does nothing. The `CLIENT_SCRIPT` target fails with no message. The next target of the same handler still runs.

Test UIBT-23-XML read the 10 rows of "UIBM Gen C" and wrote them as update set XML. The file used new sys_ids, the name "UIBM T23X" and the path `uibm-t23x`. It added the route ACL pair of set A. These are the results. [TEST]

- The preview gave 0 preview problems for 12 rows. The commit succeeded.
- The runtime URL `/now/uibm-t23x/home` showed "Clicks: 0". Two clicks gave "Clicks: 2".
- UI Builder opened the page with no repair step. It showed the same content tree, data resource, client script and handlers as for "UIBM Gen C".
- The experience page in UI Builder showed "Roles: canvas_user".
- The generator is `tests/uibt/UIBT-23-XML/gen_t23x.py`.

The test left these rows on dev435256. [TEST]

| Table | sys_id |
|---|---|
| `sys_ux_app_config` | `b09c5f06c841188e623a9696e77bf65c` |
| `sys_ux_page_registry` | `59d0ee58ec5dd0cee7530e521adf4c6e` |
| `sys_ux_screen_type` | `a2dbd3b7cb89ed7d978bd43dc05edfcc` |
| `sys_ux_app_route` | `b42b0c45dfc6c07f29a8ff677c6f295e` |
| `sys_ux_macroponent` | `e89316967e2f7eb2b540cfcb5ddacb49` |
| `sys_ux_client_script` | `dca5478face6efcf6d4c363a9e3cd3da` |
| `sys_ux_screen` | `40c3f3bfaa1a052627a2097827f8560b` |
| `sys_uib_screen_test_values` | `3a690f8c1f1652ce119fb9ebdbae5d9b` |
| `sys_ux_page_property` | two rows: `chrome_header` and `chrome_footer` |

The page shows a heading and a button. The heading shows a counter. A click on the button runs a client script and refreshes a data resource.

Rows, in creation order:

1. `sys_ux_screen_type`, as in set B.
2. `sys_ux_app_route`, as in set B.
3. `sys_ux_macroponent`, as in set B, with the five JSON fields below.
4. `sys_ux_client_script`, one row.
5. `sys_ux_screen`, as in set B.
6. `sys_uib_screen_test_values`, as in set B.

Rows 3 and 4 point at each other. The script row names the page in `sys_ux_client_script.macroponent`. The page names the script by sys_id inside `composition`. Both sides must agree. [VID 47FcXL8MEJw 0:55] So the generator must choose both sys_ids before it writes either row.

**`sys_ux_macroponent.state_properties`** (one client state parameter)

```json
[
  {
    "name": "clickCount",
    "label": "clickCount",
    "description": "",
    "fieldType": "number",
    "valueType": "number",
    "shape": "",
    "initialValue": { "type": "JSON_LITERAL", "value": 0 }
  }
]
```

The seven keys copy a real entry. [SHARE] The shortest real entry has five keys: `id`, `initialValue`, `name`, `shape`, `valueType`. [SHARE]

**`sys_ux_macroponent.data`** (one data resource)

```json
[
  {
    "definition": { "id": "b997a84053021010cbc2ddeeff7b1228", "type": "COMPOSITE" },
    "elementId": "look_up_records_1",
    "elementLabel": "Look Up Records 1",
    "eventMappings": [],
    "inputValues": {
      "table": { "type": "JSON_LITERAL", "value": "incident" },
      "encodedQuery": { "type": "JSON_LITERAL", "value": "active=true" },
      "returnFields": { "type": "JSON_LITERAL", "value": "number,short_description" },
      "orderBy": { "type": "JSON_LITERAL", "value": "sys_updated_on" },
      "sortType": { "type": "JSON_LITERAL", "value": "desc" },
      "limit": { "type": "JSON_LITERAL", "value": "10" },
      "offset": { "type": "JSON_LITERAL", "value": null },
      "queryCategory": { "type": "JSON_LITERAL", "value": "" },
      "returnFieldMetadata": { "type": "JSON_LITERAL", "value": false }
    },
    "readEvaluationMode": "EAGER"
  }
]
```

The keys and the nine `inputValues` names copy a complete "Look Up Records" entry from a Share app. [SHARE] `EAGER` means that the data resource runs when the page loads. `EXPLICIT` means that it runs only when something calls it. [SHARE] A data resource that changes server data must be `EXPLICIT`. [VID 8Q5gZMK_2Nk 4:43]

**`sys_ux_macroponent.composition`** (two components)

```json
[
  {
    "elementId": "heading_1",
    "elementLabel": "Heading 1",
    "definition": { "id": "1f6e0643eca7a637e36bd7833549ec9e", "type": "MACROPONENT" },
    "propertyValues": {
      "label": {
        "type": "CLIENT_TRANSFORM",
        "transform": {
          "operator": "CONCAT",
          "operands": {
            "type": "LIST_CONTAINER",
            "container": [
              { "type": "JSON_LITERAL", "value": "Clicks: " },
              { "type": "STATE_BINDING", "binding": { "address": ["clickCount"] } }
            ]
          }
        }
      },
      "level": { "type": "JSON_LITERAL", "value": "1" },
      "variant": { "type": "JSON_LITERAL", "value": "header-primary" },
      "hasNoMargin": { "type": "JSON_LITERAL", "value": false },
      "wontWrap": { "type": "JSON_LITERAL", "value": false }
    },
    "eventMappings": [],
    "slot": null,
    "overrides": null,
    "isHidden": { "type": "JSON_LITERAL", "value": null },
    "isHero": false,
    "isNonDestructive": false,
    "extensionPoints": [],
    "items": [],
    "styles": {}
  },
  {
    "elementId": "button_1",
    "elementLabel": "Button 1",
    "definition": { "id": "d37ce8abca89d02905fed903c8e34d8e", "type": "MACROPONENT" },
    "propertyValues": {
      "label": { "type": "TRANSLATION_LITERAL", "value": { "code": null, "comment": "", "message": "Count" } }
    },
    "eventMappings": [
      {
        "eventMappingId": "uibt01_button_1_clicked",
        "isConfiguration": false,
        "offRowStorageId": null,
        "sourceEventApiName": "sn_button.NOW_BUTTON#CLICKED",
        "sourceEventCorrelationId": null,
        "sourceEventDefinition": { "apiName": "sn_button.NOW_BUTTON#CLICKED", "id": null, "type": "UXEVENT" },
        "sourceEventSysId": null,
        "targets": [
          {
            "type": "CLIENT_SCRIPT",
            "targetId": "uibt01_target_script",
            "clientScript": { "payload": { "type": "JSON_LITERAL", "value": {} }, "sysId": "CLIENT_SCRIPT_SYS_ID" },
            "broker": null, "conditional": null, "declarativeAction": null, "event": null, "operation": null
          },
          {
            "type": "DATABROKER_OP",
            "targetId": "uibt01_target_refresh",
            "operation": {
              "dataBrokerId": "b997a84053021010cbc2ddeeff7b1228",
              "operationName": "REFRESH",
              "parentResourceId": "look_up_records_1",
              "payload": { "type": "JSON_LITERAL", "value": {} }
            },
            "broker": null, "clientScript": null, "conditional": null, "declarativeAction": null, "event": null
          }
        ]
      }
    ],
    "slot": null,
    "overrides": null,
    "isHidden": { "type": "JSON_LITERAL", "value": null },
    "isHero": false,
    "isNonDestructive": false,
    "extensionPoints": [],
    "items": [],
    "styles": {}
  }
]
```

Where each part comes from:

- The heading node copies the smallest real node in the Share files. It has 13 keys. [SHARE] The builder of UI Builder 30.1.12 writes 9 keys for the same node (test B1-06, below). [TEST]
- The `CONCAT` value copies a real formula shape. [GH]
- The button node uses the same 13 keys. The button shows only its `label` here. The real builder writes more properties, such as `variant` and `size`. [SHARE] A Heading node with only its `label` property rendered in the import tests. [TEST] A Button with only `label` rendered in test UIBT-23 (see the status note above). [TEST] A Container and a Button with empty `propertyValues` also render and open in the editor (test UIBT-32). [TEST]
- The mapping wrapper has the eight keys that every real mapping has. [SHARE]
- The `CLIENT_SCRIPT` target and the `DATABROKER_OP` target copy real targets. [SHARE] [PDI] They have 8 keys. A target that UI Builder 30.1.12 writes has 10 keys (test B1-07, below). [TEST]
- `eventMappingId` and `targetId` are free strings. Real files hold readable ids such as `srp_on_load_notification`. [SHARE]
- `CLIENT_SCRIPT_SYS_ID` stands for the sys_id of row 4.

**The target that the builder writes.** Test B1-07 put 30 handlers on one Button in UI Builder 30.1.12 and read the page after Save. [TEST] The test shows what the builder writes. It did not run the handlers. Every builder-made target has the same 10 keys: `broker`, `clientScript`, `clientTransformScript`, `conditional`, `declarativeAction`, `event`, `interaction`, `operation`, `targetId` and `type`. The printed targets above lack two of them: `clientTransformScript` and `interaction`. `clientTransformScript` is always there. It is `""` when the payload is not a script. A refresh target as the builder saved it in test B1-07:

```json
{"broker":null,"clientScript":null,"clientTransformScript":"","conditional":null,
 "declarativeAction":null,"event":null,"interaction":null,
 "operation":{"dataBrokerId":"b997a84053021010cbc2ddeeff7b1228","operationName":"REFRESH",
   "parentResourceId":"look_up_multiple_records_1",
   "payload":{"type":"JSON_LITERAL","value":{}}},
 "targetId":"XfffUdeehhpeCkhhjjjjlwMyeegddnehm","type":"DATABROKER_OP"}
```

The 8-key targets of this section work (tests UIBT-23 and UIBT-26). So the two keys are not needed to run. A generator writes all 10 keys when its file must look like the builder's file. A target in `sys_ux_screen.event_mappings` has another key set: `clientTransformScriptUxValue` in place of `interaction`. An `INTERACTION` target has no `broker` key.

**The relay rows for a shell event.** A handler whose real event belongs to the shell needs more than a target. The shell scopes seen are `sn_canvas_core`, `polaris_app_shell` and `sn_app_shell_aw`. For each such handler the builder wrote three things at Save (test B1-07). [TEST] A generator must write the same three.

| # | What to write | Detail |
|---|---|---|
| 1 | One `sys_ux_event` relay row | `event_name` = `<EVENT_NAME>_RELAY_<page sys_id>`. Label "<handler label> Relay (<page name>)". `props` copied from the real event. The builder made the row in Global, the scope of the test experience |
| 2 | `sys_ux_macroponent.dispatched_events` and the target | Add the sys_id of the relay row to `dispatched_events`. On the component, write an `EVENT` target with `event.apiName` = `<scope>.<EVENT_NAME>_RELAY_<page sys_id>` and `event.sysId` = the relay row |
| 3 | One mapping in `sys_ux_screen.event_mappings` | The source is the relay. The target is the real event, with a `MAP_CONTAINER` payload that has one `EVENT_PAYLOAD_BINDING` for each payload key |

Two handlers of the same kind on one page share one relay row. The builder also writes a relay for an operation of a shell data resource. The relay name is then `<RESOURCE_ID>_<OPERATION>_RELAY_<page sys_id>`, and the screen target is a `DATABROKER_OP` target. Events of the scopes `sn_uxf` and `sn_uxf_page` need no relay. Their targets name the real event. Chapter 6, section 6.11.13, lists all 33 handlers of the test with the target of each.

**The smallest node that UI Builder wrote.** The Cafeteria app holds the result of one builder step: add one Stylized text to an empty page and save. [GH] [VID ws0r7SJjJvg 11:23] This is the whole `composition`:

```json
[
  {
    "definition": { "id": "4335ba6dca80378f7ba7a67cd6667bec", "type": "MACROPONENT" },
    "elementId": "stylized_text_1",
    "elementLabel": "Stylized text 1",
    "eventMappings": [],
    "isHidden": { "type": "JSON_LITERAL", "value": null },
    "preset": null,
    "propertyValues": {
      "configAria": { "type": "JSON_LITERAL", "value": {} },
      "css": { "type": "JSON_LITERAL", "value": "* { }" },
      "tag": { "type": "JSON_LITERAL", "value": "h1" },
      "text": { "type": "TRANSLATION_LITERAL", "value": { "code": null, "comment": "", "message": "Managers View" } }
    },
    "slot": null,
    "styles": null
  }
]
```

The node has nine keys. It has no `overrides`, `isHero`, `isNonDestructive`, `extensionPoints` or `items`. It has `preset` = `null` and `styles` = `null`. [GH] So a builder of that time wrote fewer keys than the 13-key node above. Both forms come from working pages. The generator can write the 13-key form or the 9-key form. The 9-key form is what the current builder writes (see "What the builder writes for a new node" below). Test B1-03 ran and shows that shorter forms work too. A node with only `elementId`, `definition` and one property rendered and opened in the editor. [TEST] The first Save in UI Builder adds `"preset": null` to a node that lacks it. [TEST] So write `preset` = `null` on each node when the first Save must change nothing. The same save wrote `layout.default.items` = `[{"element_id":"stylized_text_1","styles":{}}]` and `required_translations` = `[{"message":"Managers View","comment":""}]`. [GH] This node, its layout and its translation list are one complete expected output. It is test CAF-09 in section 18.13.10.

**A property value for one breakpoint.** A breakpoint is a page width at which the layout changes. On a responsive page, a property can hold one value for each breakpoint. A GitLab repository shows the form: [GH]

```json
"hideLabel": {
  "type": "CLIENT_RESPONSIVE_QUERY",
  "value": {
    "default": { "type": "JSON_LITERAL", "value": false },
    "queries": [
      { "queryId": "custom_ff_1", "value": { "type": "JSON_LITERAL", "value": false } },
      { "queryId": "custom_ff_2", "value": { "type": "JSON_LITERAL", "value": true } }
    ]
  }
}
```

Each `queryId` is a key of `sys_ux_macroponent.form_factors`, or a built-in ID. The built-in IDs are `now_small` and `now_medium`. Pages use them while `form_factors` is `{}`. [GH] [PDI] A scripted value for one breakpoint is a `sys_ux_client_script` row named `<elementId>/<queryId>/<property>`. The same repository holds `stylized_text_1/now_default/text`. There `now_default` stands for the default, with no breakpoint. [GH] Test B1-13 confirms the name for the default: the builder named a scripted label `button_1/now_default/label`. [TEST] Test B1-11 adds two facts. [TEST] A literal value for one breakpoint makes no script row. The builder writes `now_medium` at the Medium breakpoint (1280px and below). It writes `now_small` at the Small breakpoint (500px and below). It does so also on a page that has `form_factors` keys.

**The key `scratchPad`.** Newer nodes can carry `scratchPad.uib.layout`. It holds the column model of the editor. [GH] It is editor memory, not runtime layout (test UIBT-102). [TEST] A page without the key showed the same two columns of 50 % as a page with it. Without the key UI Builder treats the section as a plain Container with grid settings. It shows the raw column labels and no column controls. With the key it shows the column controls. So a generator that wants pages that are easy to edit must write `scratchPad`. The builder writes it on column layouts only; Flexbox and Grid containers have none (test B1-06). [TEST]

**What the builder writes for a new node (test B1-06).** The toolbox sweep added all 196 toolbox entries and the 10 layouts in UI Builder 30.1.12. Then it read each node. [TEST] The test shows what the builder writes on Save. It ran nothing at runtime. Appendix E has the full catalogue. The rules are:

- A plain node has 9 keys: `definition`, `elementId`, `elementLabel`, `eventMappings` (`[]`), `isHidden` (`JSON_LITERAL` `null`), `preset` (`null`), `propertyValues`, `slot` (`null`) and `styles` (`null`). 153 of 197 single nodes have exactly these keys. 27 have no `preset` key.
- The builder writes every property of the definition with its default (178 of 184 plain nodes). It does not write a minimal node.
- The value types are `JSON_LITERAL`, `TRANSLATION_LITERAL`, `MAP_CONTAINER` and `LIST_CONTAINER`. The `code` of a `TRANSLATION_LITERAL` is `global.uxf.<sys_ux_app_config sys_id>.<page sys_ux_macroponent sys_id>.<elementId>.<property>`.
- A component whose definition has `extends` also gets the properties of the parent.
- The `elementId` is the toolbox label in lower case, with each other character as `_`, plus `_<n>`.
- Viewport, Conditional renderer and Repeater use a type name as `definition.id`: `MACROPONENT_VIEWPORT_HEADLESS`, `CONDITIONAL` and `REPEATER`.
- A bundle writes an entry in `bundles`, `bundleLink` on its nodes and `bundleLinks` on its controllers in `data`. For three bundles a dialog "Select configuration for ..." also adds 11 page `props` and the route fields `fields` and `optional_parameters`.
- A column layout is a Container with `scratchPad.uib.layout.columnSection` and child Containers.

Chapter 7, section 7.3.6 has the detail.

**What a minimal node costs (test UIBT-102).** A minimal node is enough for the runtime. But the editor needs `eventMappings` on every node. Without it the editor rule "Remove orphaned page event handlers" fails on each open. A Save does not repair the node. [TEST] So the smallest node for a clean editor has `elementId`, `elementLabel`, `definition`, `propertyValues` and `eventMappings`.

**Three more edge cases (test UIBT-102).** [TEST]

- A binding to an undeclared `props` name gives an empty value and no error.
- A root node that `layout.default.items` does not name is in the DOM with a box of 0 by 0 pixels. The user does not see it.
- Layout `"version": "3.0.0"` renders and opens. The editor then has no breakpoint picker.

**The worked example of Chapter 4 (test UIBT-100).** The page of Chapter 4, section 4.19 works as written. [TEST] It has two nodes, one data resource, one client state parameter, one client script and three event targets. It ran by Table API and by update set commit. UI Builder opened it with no repair prompt. The event `sn_uxf.DATA_FETCH_SUCCEEDED` fires after a `REFRESH`. So this page is a second proven pattern next to set C.

**Event identity (test UIBT-101).** [TEST]

- `event.sysId` = `null` works at runtime. But UI Builder shows one error issue for each such target. Write the real sys_id.
- The runtime follows `event.apiName`. The Events tab label follows `event.sysId`.
- `eventMappingId` and `targetId` are free texts.
- A UI Builder Save rewrites a plain string alert `content` in a stored payload to `translate(<text>)`.

**Children of a node.** A parent node has no `composition` key of its own. Its children stand in `overrides.composition`, and their layout stands in `overrides.layout`. Each child names its place with `slot`. [GH] A program that reads only the top level of `composition` misses most nodes. On the copied record page of the Cafeteria app it finds 8 of 46 nodes. [GH] So the self-check of a generator must walk `overrides.composition` at every level.

**`sys_ux_macroponent.layout`** (the two components, placed)

Use the layout of set B and put two entries in `default.items`:

```json
"items": [
  { "element_id": "heading_1", "styles": {} },
  { "element_id": "button_1", "styles": {} }
]
```

Each `element_id` must equal an `elementId` in `composition`. [SHARE]

**`sys_ux_macroponent.required_translations`**

```json
[ { "message": "Count", "comment": "" } ]
```

Every `TRANSLATION_LITERAL` message on the page is listed here. [GH] A business rule named "Extract translations from UX Macroponent" runs before insert and update. It parses `composition`, `data` and `internal_event_mappings`. It collects the translated messages from them. It also collects `helpers.translate` calls from inline scripts that have no `scriptSysId`. Then it writes the result to `required_translations` as JSON with an indent of four spaces. [PDI] So an interactive save builds this list again. Whether a generator must write the list depends on the write path. [TEST]

- **Update set commit:** the rule does not run. The generator must write the full list itself.
- **Fluent install:** no business rule runs. The list stays as the source wrote it (test UIBT-80). The generator must write the full list itself.
- **Table API insert or update:** the rule runs and builds the whole list again from the page JSON. Test UIBT-40 sent one of two messages and got both back. Each entry also gets `"code": ""`.

The first Save in UI Builder added `"code": ""` to each entry of an imported page. The key order was `message`, `code`, `comment`. [TEST] That page came in by update set. On a Table API insert the platform adds `code` at once, before any Save (tests UIBT-20 and UIBT-40). [TEST] One side finding: the text `${x}` inside a `TRANSLATION_LITERAL` message is not shown at runtime. [TEST]

**`sys_ux_macroponent.internal_event_mappings`** stays `{}` in this example. It holds page-level handlers. Its keys are event names such as `MACROPONENT_READY`. Each value is an array of targets with no mapping wrapper. [GH]

**Row 4: `sys_ux_client_script`**

| Field | Value | Set by |
|---|---|---|
| `sys_ux_client_script.name` | `Count click` | G |
| `sys_ux_client_script.macroponent` | sys_id of row 3 | G |
| `sys_ux_client_script.type` | `default` | G |
| `sys_ux_client_script.target` | `macroponent` | G |
| `sys_ux_client_script.script_api_version` | `2.0.0` | G |
| `sys_ux_client_script.includes` | empty | G |
| `sys_ux_client_script.required_translations` | `[]` | G |
| `sys_ux_client_script.script` | the script below | G |

```js
/**
 * @param {params} params
 * @param {api} params.api
 * @param {any} params.event
 * @param {any} params.imports
 * @param {ApiHelpers} params.helpers
 */
function handler({api, event, helpers, imports}) {
    api.setState('clickCount', api.state.clickCount + 1);
}
```

The comment block and the `handler` signature are the builder default. [SHARE] `api.setState` and `api.state` are the most used members in real scripts. [PDI]

![Event mappings of a page in UI Builder](../images/07-page-event-mappings.jpg)

The order of the targets in one mapping is not a promise of run order. One speaker advises this: put a refresh on the "Operation succeeded" event of the data resource that writes, not behind the execute target. [VID RcQJLoa5jLA 35:25]

**Three more things that a real page often needs.** They are not in this example.

- **A scripted property value.** Each one is its own `sys_ux_client_script` row with `type` = `transform`. Its `name` is `<elementId>/<property>`. The function is `evaluateProperty({api, helpers})`. The node points at it with `{"type":"CLIENT_TRANSFORM_SCRIPT","script":{"apiVersion":"2.0.0","inlineScript":null,"scriptSysId":"..."}}`. [SHARE] Test UIBT-30 wrote this form, and it works. The name form is a convention, not a key: a row named "UIBM T30 heading_1/label" worked too. [TEST] The builder itself writes the name `<elementId>/now_default/<property>` and all five keys of `script` (test B1-13). [TEST] A script on a handler payload is not a row: the builder writes it as `inlineScript`. The builder deletes the row when the author deletes the component.
- **A link to another page.** This needs four things. First, a `sys_ux_event` relay row named `NAV_ITEM_SELECTED_RELAY_<page sys_id>`. Second, its sys_id in `sys_ux_macroponent.dispatched_events`. Third, an `EVENT` target with the relay's api name and sys_id. Fourth, an entry in `sys_ux_screen.event_mappings` that maps the relay to `sn_canvas_core.NAV_ITEM_SELECTED`. [SHARE] The Cafeteria app shows a second form. All five of its screens have an empty `event_mappings` field. Its list page maps `sn_uib_base_aw.LIST#NAV_ITEM_SELECTED` to `sn_canvas_core.NAV_ITEM_SELECTED` inside `internal_event_mappings` of the page. [GH] The videos show that navigation works there. Test UIBT-34 wrote all forms by hand, and all work. [TEST] The four-part form opened the target page. Two short forms opened it too, with an empty `sys_ux_screen.event_mappings` and no relay row. In the first short form, an `EVENT` target on a component names `sn_canvas_core.NAV_ITEM_SELECTED` directly. In the second, a handled event of the page has an `internal_event_mappings` entry that targets `sn_canvas_core.NAV_ITEM_SELECTED`. [TEST] Real relay rows on the instance have 10 props, not 9. The tenth is `navigationOptions`. [PDI] The `api.emit('NAV_ITEM_SELECTED', ...)` call of the platform List page is now tested (test UIBT-110). [TEST] A client script that calls `api.emit('NAV_ITEM_SELECTED', payload)` navigates with no event row, no entry in `dispatched_events`, no screen mapping and no `internal_event_mappings` key. The app shell takes the plain name. A custom relay is different. It needs three things: the `sys_ux_event` row, its sys_id in `dispatched_events`, and a mapping in `sys_ux_screen.event_mappings`. Its name is free; the suffix `_RELAY_<sys_id>` is a habit. Without the screen mapping, or without the entry in `dispatched_events`, the emit does nothing and shows no error. [TEST] The four-part form is what UI Builder writes, so keep it as the default.
- **A page parameter.** Each name in `sys_ux_app_route.fields` and `sys_ux_app_route.optional_parameters` appears again as an entry of `sys_ux_macroponent.props`. [SHARE] Parameters belong to the page and are the same for every variant. [VID -OicoBuL4pY 8:48] Test UIBT-05 wrote `fields` = `table,sysId` and `optional_parameters` = `extra`. A `props` entry with these 11 keys works. [TEST]

```json
{ "defaultValue": "", "description": "", "disabled": false, "fieldType": "string",
  "label": "Table", "mandatory": false, "name": "table", "readOnly": true,
  "selectable": false, "typeMetadata": null, "valueType": "string" }
```

A value reads the parameter with `{"type":"CONTEXT_BINDING","binding":{"address":["table"],"category":"props"}}`. An optional parameter goes in the URL as `/params/<name>/<value>` after the required parts. A URL with a missing required parameter shows "Page not found". [TEST]
- **Node styles.** Write the `styles` of a node in the form `{"default":{...}}`. A flat CSS map works at runtime, but UI Builder 30.1.12 does not show it on the stage or in the Styles panel (test UIBT-41). [TEST]

The test run of 2026-11-27 also confirmed these shapes of this section with rows written through the Table API: the 13-key node, the eight-key mapping wrapper, the seven-key state entry, the Look Up Records entry and the `DATABROKER_OP` target (tests UIBT-20 to UIBT-32). [TEST] Children in `overrides.composition` with their layout in `overrides.layout` work for flex and grid containers (test UIBT-32). [TEST] `internal_event_mappings` with the key `MACROPONENT_READY` works (test UIBT-37). [TEST] Chapters 4 to 8 hold the detail for each shape.

### 18.6.4 Set D: a transform data broker with its ACL

A transform data broker is a data resource definition with a server script. Its table is `sys_ux_data_broker_transform`.

![A data resource in the UI Builder data panel](../images/06-data-resource-controller.jpg)

Sources: the smallest real experience on Share, and our Fluent `Record()` test. [SHARE] [TEST]

**Row 1: `sys_ux_data_broker_transform`**

| Field | Real value (Share, "Rest API") | Set by |
|---|---|---|
| `sys_ux_data_broker_transform.name` | `Rest API` | G |
| `sys_ux_data_broker_transform.api_name` | `global.Rest API` | R |
| `sys_ux_data_broker_transform.script` | `function transform (input) { ... }` | G |
| `sys_ux_data_broker_transform.props` | empty in this row. A JSON array of inputs in other rows. | G |
| `sys_ux_data_broker_transform.mutates_server_data` | `false` | G |
| `sys_ux_data_broker_transform.private` | `false` | D |
| `sys_ux_data_broker_transform.schema_version` | `1.0.0` | G |
| `sys_ux_data_broker_transform.required_translations` | `[ ]` | G |
| `sys_ux_data_broker_transform.output_schema` | empty | G |
| `sys_ux_data_broker_transform.acl_failure_result` | empty | G |
| `sys_ux_data_broker_transform.description` | free text | G |

The table `sys_ux_data_broker_transform` defines only `script` and `acl_failure_result` itself. It takes `mutates_server_data` and `output_schema` from its parent table `sys_ux_data_broker_simple`. It takes the other fields from `sys_ux_data_broker`. [PDI] In the payload, all of them are elements of the `sys_ux_data_broker_transform` record.

Rules for the fields:

- `api_name` is `<scope string>.<name>`. A business rule sets it when `name` changes. It keeps spaces and punctuation of the name. [PDI] [SHARE] After our Fluent install the field was empty, because the install did not run the rule. [TEST] Test UIBT-81 wrote `api_name` in the Fluent source. The install kept the value, and the broker ran on a page and returned its text. [TEST] The value must be free on the target. An install drops a broker whose `api_name` exists, and it still says "Installation completed". The only trace is a "Duplicate entry" error in `syslog` (test UIBT-226). [TEST] In Fluent, `Acl({dataBroker: ...})` accepts only the sys_id string of a `sys_ux_data_broker_transform` row. A `Record()` constant of that table fails the type check. With `dataBroker` set, the ACL name is the broker sys_id. [TEST] Test UIBT-27 wrote set D with a page outside Fluent, as an update set. It passed. An update set commit keeps the `api_name` of the payload. [TEST]
- The script is one function named `transform`. It takes one argument. The argument's keys are the names in `props`. The return value is the output of the data resource. [PDI] An anonymous function fails. [VID KhySvnQ0j28 18:24]
- A `props` entry has the keys `name`, `label`, `description`, `readOnly`, `fieldType`, `mandatory`, `defaultValue`. [SHARE] A business rule stops two entries with the same `name`. That rule parses `props` as JSON. [PDI] So write `[]` for no inputs, as our Fluent test did. [TEST] A second rule, "Databroker Definition Validator", stops a save when `props` or `output_schema` holds text that is not valid JSON. Its messages are `Invalid JSON for databroker properties` and `Invalid JSON for databroker output schema`. An empty field passes. [PDI]
- `required_translations` lists each prop `label` and `description`. [SHARE]
- `output_schema` is empty on all 19 brokers in the Share files. Their pages still bind to outputs. [SHARE]
- Set `mutates_server_data` to `true` for a broker that writes. Then the page must use `EXPLICIT` and an `EXECUTE` operation. [SHARE]

**Row 2: `sys_security_acl`**

| Field | Value | Set by |
|---|---|---|
| `sys_security_acl.name` | the sys_id of row 1 | G |
| `sys_security_acl.type` | `6d9c40e9531210101cb3ddeeff7b12f6` (`ux_data_broker`) | G |
| `sys_security_acl.operation` | `execute` | G |
| `sys_security_acl.active` | `true` | G |
| `sys_security_acl.admin_overrides` | `true` | G |
| `sys_security_acl.advanced` | `false` | G |
| `sys_security_acl.decision_type` | `allow`. Always write it: a commit stores it empty, and a script action then sets `allow` (test UIBT-F2) | G |

**Row 3: `sys_security_acl_role`**

| Field | Value | Set by |
|---|---|---|
| `sys_security_acl_role.sys_security_acl` | sys_id of row 2 | G |
| `sys_security_acl_role.sys_user_role` | sys_id of a role, for example `canvas_user` | G |

The Share files hold 20 brokers: 19 transform brokers and one REST broker. Each one ships exactly one such ACL. [SHARE] On the PDI, 1293 of 1303 transform brokers have at least one. [PDI] Without the ACL, speakers report "ACL failed for data broker", a 403 error, or "ACL did not allow execution". [VID 4IXL7Ki2oxI 5:48] [VID tbjxRXdhYmI 8:31] [VID HxUjSjEVXyE 2:45] An ACL with operation `read` in place of `execute` also fails. [VID KhySvnQ0j28 12:27] Test UIBT-27 confirms both failures, also for `admin` (below). [TEST] Some platform data resources that write need inputs that no document lists. One speaker found that "Insert Knowledge Comment" needs a parent id. [VID 8oltOmJFqLc 3:23] Test each one before the prompt uses it.

**Use on a page.** The page names the broker in `data`:

```json
{
  "definition": { "id": "039a1499db552110e527c586059619f4", "type": "TRANSFORM" },
  "dependencies": {},
  "elementId": "rest_api_1",
  "elementLabel": "Rest API 1",
  "eventMappings": [],
  "inputValues": {},
  "readEvaluationMode": "EAGER"
}
```

This is the whole `data` array of the real page. A heading on that page binds its label with `{"type":"DATA_OUTPUT_BINDING","binding":{"address":["rest_api_1","output"]}}`. [SHARE]

**Test UIBT-27: set D with a page, as an update set.** The test ran on 2026-11-28 on dev435256, with UI Builder 30.1.12. [TEST] A generator wrote 16 rows as update set XML: the experience "UIBM T27" (path `uibm-t27`), one page and three transform brokers. The preview showed 0 problems. The commit needed no elevated role. The instance kept `api_name` = `global.<name>` as the payload wrote it. [TEST]

| Broker | ACL in the file | `admin` | User with `uibm_t27_role` | User without the role |
|---|---|---|---|---|
| "UIBM T27 Broker A" | operation `execute`, role `uibm_t27_role` | works | works | status 403 |
| "UIBM T27 Broker B" | none | status 403 | status 403 | status 403 |
| "UIBM T27 Broker C" | operation `read`, role `uibm_t27_role` | status 403 | status 403 | status 403 |

So set D works outside Fluent. Three rules follow. [TEST]

- A broker with an `execute` ACL works for the role holder and for `admin`.
- A broker with no ACL fails for everyone, also for `admin`. `admin_overrides` cannot help where no ACL row exists.
- An ACL with the operation `read` fails for everyone, also for `admin`.

The page runs its brokers in one call: `POST /api/now/uxf/databroker/exec/macroponent`. The HTTP status is always 200. The body is multipart, with one JSON part and one status for each data resource. [TEST] A refused part is this:

```json
{"pipelineId":"t27_b_1","evaluationId":"FfBCs","evaluation":[{"executionResult":{},
 "errors":["ACL failed for data_broker with no defined failure result."],
 "status":403,"parentResourceId":null,"executionTime":0,
 "sysId":"c1c07abbbc3716e6d0ca0535165533fe"}]}
```

The call `/api/now/uxf/databroker/exec` is not the broker call. It is the own call of the app shell for the page properties. [TEST] A refused broker gives an empty output. The bound heading showed "B:" with no text, and the page showed no error. [TEST] So a test must read the body parts, or the bound text on the page.

Each `data` entry of the test page had `inputValues` = `{"who":{"type":"JSON_LITERAL","value":"the T27 page"}}`. Each heading used `CONCAT` with a `DATA_OUTPUT_BINDING` of the address `["t27_a_1","output","text"]`. The broker script runs as the session user. [TEST] An older text here said that the "Refresh" button of the page sent no request. That was wrong. [TEST] Test UIBT-111 wrapped `window.fetch` and clicked the button. The click DOES send a request: one `POST /api/now/v1/batch` with the three `REFRESH` calls. Broker A answers with its text, and brokers B and C answer "ACL failed". Broker A returns the same text on every run, so nothing changes on the page. That hid the request. The request is also not `/api/now/uxf/databroker/exec`, where the first test looked. [TEST] UI Builder did not open the page in this test.

**Server code in a scoped app** can need `sys_scope_privilege` rows. All 52 such rows in the Share apps come from server scripts. None comes from a UX record. [SHARE]

### 18.6.5 Set E: a workspace with a list menu

A workspace is an experience on the Workspace App Shell with standard pages. Source: our Fluent test. One `Workspace()` call, one `UxListMenuConfig()` call and one `Applicability()` call wrote 30 rows. [TEST] The same rows can go into update set XML.

**Part 1: the 23 rows of `Workspace()`** [TEST] [SDK]

| Count | Table | Content |
|---|---|---|
| 1 | `sys_ux_app_config` | `name` = title, `landing_path` = `home`, `active` = `true`, `description` = `Workspace created by Fluent` |
| 1 | `sys_ux_page_registry` | as set A row 2 |
| 1 | `sys_ux_registry_m2m_category` | `page_registry` = the registry, `experience_category` = `afb4e3e173322010f0ca1e666bf6a726`, `order` = `1000` |
| 7 | `sys_ux_page_property` | `chrome_toolbar`, `chrome_tab`, `chrome_header`, `chrome_footer`, `listConfigId`, `view`, `wbApplicabilityConfigId` |
| 4 | `sys_ux_screen_type` | Record Default, List Page, Dashboards Default, Simple List |
| 4 | `sys_ux_app_route` | route types `record`, `list`, `home`, `simplelist` |
| 4 | `sys_ux_screen` | one per route, `order` = `0`, no condition |
| 1 | `sys_ux_macroponent` | "Record Default", a copy of the standard record page |

The four routes:

| `sys_ux_app_route.route_type` | `fields` | `optional_parameters` | `sys_ux_screen.macroponent` |
|---|---|---|---|
| `record` | `table,sysId` | `query,extraParams,views,selectedTab` | the new "Record Default" row |
| `list` | empty | `listId` | `2c08111d0fc21010036a83fa68767ef6` (List) |
| `home` | empty | `sysId,edit,tabSysId,filter,element` | `163a913b532c0110aab9ddeeff7b1241` (Dashboards) |
| `simplelist` | `table` | `listTitle,query,disableInlineEditing` | `8515f3e853031010ffa5ddeeff7b1297` (Simple List) |

Three of the four screens point at platform pages. Only the record page is a new macroponent. [SDK] A workspace reuses store pages by screen row alone. [SHARE]

The seven page properties:

| `sys_ux_page_property.name` | `type` | `value` |
|---|---|---|
| `chrome_header` | `json` | as set A |
| `chrome_footer` | `json` | as set A |
| `chrome_toolbar` | `json` | array of two items, `home` and `list`. See below. |
| `chrome_tab` | `json` | the "+" menu and tab limits. See below. |
| `listConfigId` | `string` | sys_id of the `sys_ux_list_menu_config` row |
| `view` | `string` | `workspace-<app config sys_id>` |
| `wbApplicabilityConfigId` | `string` | the app config sys_id |

```json
[
  { "id": "home", "label": { "translatable": true, "message": "Home" }, "icon": "home-fill",
    "routeInfo": { "route": "home" }, "group": "top", "order": 100,
    "badge": {}, "presence": {}, "availability": {}, "viewportInfo": {} },
  { "id": "list", "label": { "translatable": true, "message": "List" }, "icon": "list-fill",
    "routeInfo": { "route": "list" }, "group": "top", "order": 200,
    "badge": {}, "presence": {}, "availability": {}, "viewportInfo": {} }
]
```

```json
{
  "contextual": ["record"],
  "newTabMenu": [
    {
      "label": { "translatable": true, "message": "New incident" },
      "routeInfo": { "route": "record", "fields": { "table": "incident", "sysId": "-1" }, "multiInstField": "sysId" },
      "condition": { "tableDescription": { "table": "incident", "canCreate": true } }
    }
  ],
  "maxMainTabLimit": 10,
  "maxTotalSubTabLimit": 30
}
```

The first block is `chrome_toolbar`. The second is `chrome_tab`. [SDK] Each `routeInfo.route` must equal a `route_type` of the experience. A route that does not exist renders "Not found". [VID BbkUbv8BfAI 29:17] Test UIBT-52 confirms it: a toolbar item with an unknown route opens "Page not found". [TEST] A third toolbar item opened a custom page (test UIBT-52). A `chrome_tab` value with two tables showed "New incident" and "New problem" in the "+" menu (test UIBT-53). [TEST]

Two values differ from what a hand-built workspace holds. In the exported Conference Notes app, `wbApplicabilityConfigId` holds a `sys_ux_applicability` sys_id, and `view` holds a `sys_ui_view.name`. [GH] `Workspace()` writes the app config sys_id into both. [SDK] The two sources disagree. Two tests settle part of it. [TEST]

- `view` must hold a `sys_ui_view.name`. Test UIBT-54 wrote `view` = `uibm_t54`, and the record page showed the four fields of that view. The `Workspace()` value `workspace-<app config sys_id>` names no view. The form then falls back to the default view. [TEST]
- The app config sys_id in `wbApplicabilityConfigId` does no harm (test UIBT-50). Whether an audience sys_id changes anything was not tested. [UNSURE]

One platform rule supports the first form. The delete rule "Cascade Delete - UX Page Metadata" on `sys_ux_page_registry` reads `wbApplicabilityConfigId` as the sys_id of a `sys_ux_applicability` row. It deletes that row and its `sys_ux_applicability_m2m_list` rows. [PDI]

All eight page property rows of our Fluent test had an empty `unique_name`. [TEST] The workspace still opened. [TEST] An empty `unique_name` did no harm at runtime or on a UI Builder visit (test UIBT-103). [TEST] The field is also not unique: two rows with one name got the same value. Route-level properties and a later settings Save are not tested. [UNSURE] A Table API insert fills the field. In test UIBT-50 the form was `global.<registry sys_id>.root.global.<name>`. [TEST] In Fluent, a `Record()` page property can carry `unique_name` in the source, and the install keeps it (test UIBT-82). [TEST]

Test UIBT-50 wrote the 23 rows of part 1 through the Table API in Global. Part 1 works as printed. The home, list and record routes render. UI Builder opens the workspace and writes nothing. [TEST] The same insert filled `sys_ux_page_property.required_translations`. [TEST]

One limit of the `Workspace()` record page matters for a sidebar tab. That page has the viewports `modalContainerViewport`, `record_page_tabs` and `viewport_gph`. It has no viewport `contextual_sidebar`. A route with `parent_macroponent_composition_element_id` = `contextual_sidebar` showed no tab there. The tab showed on a copy of the Global page "Record", which has that viewport (test UIBT-64). [TEST]

**Part 2: the list menu** [TEST] [SDK]

| Order | Table | Fields to set |
|---|---|---|
| 1 | `sys_ux_applicability` | `name`, `description`, `active` = `true`, `role_names` (for example `itil,admin`) or `roles` (sys_id list); `api_name` = `<scope string>.<name>` |
| 2 | `sys_ux_list_menu_config` | `name`, `description`, `active` = `true` |
| 3 | `sys_ux_list_category` | `title`, `order`, `active` = `true`, `configuration` = row 2 |
| 4 | `sys_ux_list` | `title`, `table`, `condition`, `columns`, `order`, `active` = `true`, `category` = row 3, `configuration` = row 2 |
| 5 | `sys_ux_applicability_m2m_list` | `list` = row 4, `applicability` = row 1, `order`, `active` = `true` |
| 6 | `sys_ux_page_property` | `name` = `listConfigId`, `type` = `string`, `value` = sys_id of row 2 |

Notes:

- A read after the install shows `sys_ux_applicability.api_name`: `x_906694_uibm_a.UIBM Scoped Audience`. [TEST] The field is a calculated field, and neither an install nor a commit stores it (test UIBT-226). [TEST] A read after a commit shows `global.UIBM T104A Audience` (test UIBT-104), and a query by that value finds no row. Only a Table API insert stores it (test UIBT-51). [TEST] Writing it does no harm.
- `sys_ux_list.hide_checkbox_hover` and `sys_ux_list.hide_drag_and_drop` have the dictionary default `true`. [TEST]
- Part 2 works as printed through the Table API. The category and two lists showed on the list page (test UIBT-51). [TEST]
- `sys_ux_list.columns` and `sys_ux_list.view` are alternatives. Set one and leave the other empty. [PDI]
- `sys_ux_list` has 41 `hide_*` fields. [PDI] The Fluent build writes 40 of them as `false`; it has no property for `hide_context_actions`. It also writes `live_updates` = `off` and `max_characters` = `4000`. [GH]
- `sys_ux_list.condition` is an encoded query. Our test used `active=true^EQ`. [TEST]
- In one real app, only one of two lists has an audience row. [GH] So the m2m row may look optional. It is optional for `admin` only. Test UIBT-51 showed it for `admin`: a list with no `sys_ux_applicability_m2m_list` row still showed. [TEST] Test UIBT-115 opened the list menu as other users. A list with no `sys_ux_applicability_m2m_list` row is hidden from users without the role `admin`, also when they can read the table. [TEST] So a generator writes one m2m row for every list.

**Part 3: what this set still lacks**

| Missing item | Evidence |
|---|---|
| A `ux_route` ACL. `Workspace()` creates none. | [TEST] Our workspace opened for an admin user with no ACL. A Global page with no ACL of its own needs `canvas_user` or one of three App Engine Studio roles (test UIBT-09). [TEST] Test UIBT-106 opened a Fluent workspace with no ACL as users without the role `admin`: `canvas_user` opens it, and a user with no role gets "Access Denied". [TEST] |
| A dashboard for the home page. The SDK guide calls it "mandatory for the workspace to function correctly". | [SDK] Our home page loaded with the text "You don't have any dashboards yet". [TEST] Test UIBT-50 saw the same text, and nothing else broke. [TEST] Test UIBT-55 added a dashboard, and the home page showed it. The home page needs no literal. One `par_dashboard_visibility` row for the experience is enough. [TEST] Part 4 gives the rows. |
| `actionConfigId`, `ribbonConfigId`, `chrome_main`, `chrome_preferences`, search properties. The exported Conference Notes workspace has 16 page properties. | [GH] |
| A page of your own. Add it with set B or set C. Add a `chrome_toolbar` item for it. | [SDK] |

A speaker calls it "the best approach" to copy the page properties of a shipped workspace. [VID UIpIx6n_uyg 17:01]

**Part 4: a dashboard for the home page (test UIBT-55)**

Test UIBT-55 wrote six kinds of row through the Table API. The home page of the test workspace then showed the dashboard, with a heading and a donut chart. [TEST]

| Order | Table | Fields to set |
|---|---|---|
| 1 | `par_dashboard` | `name`, `active` = `true`, `certified` = `false`, `description` |
| 2 | `par_dashboard_tab` | `name`, `dashboard` = row 1, `order` = `0`, `active` = `true` |
| 3 | `par_dashboard_canvas` | `dashboard` = row 1, `dashboard_tab` = row 2. `layout` can stay empty. |
| 4 | `par_dashboard_widget` (one row for each widget) | `name`, `canvas` = row 3, `component` = the component sys_id, `component_props` = JSON, `x`, `y`, `w`, `h` |
| 5 | `par_dashboard_visibility` | `dashboard` = row 1, `experience` = the `sys_ux_page_registry` row of the workspace |
| 6 | `par_dashboard_permission` | `dashboard` = row 1, `user`, and `owner`, `can_read`, `can_write`, `can_share` = `true` |

Notes:

- The home page of a `Workspace()` workspace is the stock page "Dashboards" (`163a913b532c0110aab9ddeeff7b1241`). It needs no literal. Row 5 is enough. [TEST]
- With row 5 in place, the text "You don't have any dashboards yet" was gone. The URL changed by itself to `/now/<path>/home/params/sys-id/<par_dashboard sys_id>/edit/false`. [TEST]
- With two visible dashboards, the home page opened the dashboard that the user viewed last. [TEST]
- A literal can pick one dashboard. The test made a second route. Its `sys_ux_screen.macroponent` was the stock page "Dashboards". Its `sys_ux_screen.macroponent_config` held the usual seven keys and the two keys below. That route opened the chosen dashboard. [TEST]

```json
"sysId": { "type": "JSON_LITERAL", "value": "<par_dashboard sys_id>" },
"edit": { "type": "JSON_LITERAL", "value": "" }
```

- The prop name is `sysId`. The names `dashboardSysId` and `defaultDashboard` are props of the dashboard component on the Service Operations Workspace page. They are not props of the page "Dashboards". [PDI]
- Three fields can stay empty: `par_dashboard_canvas.layout`, `par_dashboard_widget.stored_component` and `par_dashboard_widget.required_translations`. Stock rows fill all three. The dashboard rendered without them. [TEST]
- The instance filled `par_dashboard.grid` = `48` and `par_dashboard.ready_to_migrate` = `Not Applicable`. [TEST] The heading widget used `x` 0, `y` 0, `w` 48 and `h` 3.
- The heading widget used the component `1f6e0643eca7a637e36bd7833549ec9e` (Heading). The donut widget was a copy of a stock widget of the dashboard "Overview". [TEST]
- A page view changed one row outside the set: the `sys_user_preference` row `com.snc.par.dashboards.ui.preferences` of the user. It lists the dashboards viewed last. [TEST]
- Check I ran in test UIBT-107 and passed. The six kinds of `par_dashboard*` row import as update set XML with 0 preview problems, and the dashboard shows. [TEST] Only `admin` viewed the dashboard. [UNSURE]

### 18.6.6 Set F: a declarative action with payload and add-on event mapping

A declarative action is a button or menu item that a record defines, with no change to the page. This set makes a "UXF Client Action": the action sends a payload to an event that the page handles. Sources: two real apps and the PDI. [GH] [SHARE] [PDI]

![Records of a declarative action that raises a page event. Grey boxes are rows that the platform makes on a Table API insert. The add-on event mapping is the link to the page event.](../diagrams/ch18-da-chain.svg)

Rows, in creation order:

**Row 1: `sys_ux_event`** (the event that the page handles)

| Field | Real value | Set by |
|---|---|---|
| `sys_ux_event.event_name` | `MY_TASKS_APPROVE` | G |
| `sys_ux_event.label` | `My tasks approve` | G |
| `sys_ux_event.props` | `[{"name":"sysId","fieldType":"string","label":"Sys ID","interfaceApiName":null,"typeMetadata":null,"mandatory":false,"readOnly":false},{"name":"table", ...}]` | G |
| `sys_ux_event.schema_version` | `1.0.0` | G |
| `sys_ux_event.required_translations` | not shown in the sources; write `[]` | G |

The event's api name is `<scope string>.<event_name>`. No field stores it. [SHARE] A business rule stops a second event with the same `event_name` in the same scope. [PDI]

**Row 2: the page `sys_ux_macroponent`** gets two changes.

- Add the sys_id of row 1 to `sys_ux_macroponent.handled_events`. It is a comma list of sys_ids, not JSON. [GH]
- Add a key to `sys_ux_macroponent.internal_event_mappings`. The key is the api name, for example `x_104095_dashboa_0.MY_TASKS_APPROVE`. The value is an array of targets. [SHARE]

**Row 3: `sys_declarative_action_payload_definition`**

| Field | Real value | Set by |
|---|---|---|
| `sys_declarative_action_payload_definition.label` | `Approve` | G |
| `sys_declarative_action_payload_definition.action_key` | `MY_TASKS_APPROVE_ACTION` | G |
| `sys_declarative_action_payload_definition.applicable_to` | `035d270073151010c342d5fdbdf6a715` (model "Evam") | G |
| `sys_declarative_action_payload_definition.payload_template` | `{ "table": "{{table}}", "sysId": "{{sys_id}}" }` | G |
| `sys_declarative_action_payload_definition.payload_field_table` | `var__m_sys_declarative_action_payload_field_<row 3 sys_id>` | Nobody. It is a calculated field (read-only case UIBT-136). [PDI] The dictionary row has `virtual` = `true` and `read_only` = `true`. The platform computes the value from the sys_id on every read. That is why test B1-18 saw it filled after a form save. [TEST] A generator need not write it. |

A business rule stops an insert when `payload_template` is not valid JSON. [PDI]

**Rows 4: `sys_declarative_action_payload_field`**, one row for each leaf key of the template.

| Field | Real value | Set by |
|---|---|---|
| `sys_declarative_action_payload_field.element` | `sysId` | R |
| `sys_declarative_action_payload_field.label` | `sysId` | R |
| `sys_declarative_action_payload_field.internal_type` | `string` | R |
| `sys_declarative_action_payload_field.default_value` | `{{sys_id}}` | R |
| `sys_declarative_action_payload_field.max_length` | `100` | R |
| `sys_declarative_action_payload_field.model` and `model_id` | sys_id of row 3 | R |
| `sys_declarative_action_payload_field.name` | `var__m_sys_declarative_action_payload_field_<row 3 sys_id>` | R |

The business rule "Generate / Update Variables" makes these rows after an interactive save of row 3. It walks the template. A nested key gets a path with `@` between the parts, such as `fields@sysId`. It also sets `configurable` to `true`. [PDI]

**Rows 5: `sys_declarative_action_payload_mapping`**, one row for each model in `applicable_to`.

| Field | Real value | Set by |
|---|---|---|
| `sys_declarative_action_payload_mapping.label` | `Approve Evam` (the definition label, a space, the model name). This is the form-save form: test B1-18 got "UIBM S18 Payload Form". [TEST] A Table API insert writes the definition label, a space and the model sys_id: `UIBM T57 Payload 360935e9534723003eddddeeff7b127d` (test UIBT-57). [TEST] | R |
| `sys_declarative_action_payload_mapping.action_payload_definition` | sys_id of row 3 | R |
| `sys_declarative_action_payload_mapping.model` | the model sys_id | R |
| `sys_declarative_action_payload_mapping.payload_map` | `table={{table}}^sysId={{sys_id}}^EQ`. This example is for the Evam model. For the Form model the tokens are `{{table}}` and `{{sysId}}`, so the value is `table={{table}}^sysId={{sysId}}^EQ` (test UIBT-57). [TEST] For the List model the tokens are `{{table}}` and `{{sysIds}}`, and the platform wrote `sysIds={{sysIds}}^table={{table}}^EQ` (test UIBT-58b). [TEST] | R |

The business rule "Generate / Update Map Records" makes these rows. It builds `payload_map` from the field rows as `<element>=<default_value>^`. [PDI]

Rows 4 and 5 are the clearest case of platform side effects. A speaker shows that the platform creates the payload field rows and the payload mapping rows when the definition is saved. [VID TyFm1DI_8qE 5:14] [VID OzUPW2h_PSo 9:58] So a generator that writes update set XML must write them itself. Both Share apps that ship a payload definition also ship its field rows and mapping rows. [SHARE] [GH]

This rule is true for XML and for Fluent. A Fluent install makes no payload field row and no payload mapping row either; it fills `payload_field_table` of the definition (test UIBT-226). [TEST] Whether the action works without them on the Fluent path needs a browser. [UNSURE] On a Table API insert of the definition, the platform makes the payload field rows and the payload mapping row itself (test UIBT-57). [TEST] A generator that uses the Table API must not write them again. A second copy doubles the rows. Section 18.8.1 compares the write paths.

Test B1-18 confirmed rows 4 and 5 for a form save. [TEST] The definition was saved on its platform form. The platform added three field rows, three `sys_documentation` rows and one mapping row. The `sys_documentation` rows hold one label per field. A key with a literal value, such as `"note": "UIBM S18"`, also gets a field row. Its `default_value` is the literal. The `payload_map` was `sysId={{sysId}}^note=UIBM S18^table={{table}}^EQ`. So the order of the parts is not the order of the template. A generator must not rely on it.

The label of row 5 follows the write path:

| Write path | `sys_declarative_action_payload_mapping.label` | Test |
|---|---|---|
| Form save | definition label, space, model name | B1-18 |
| Table API insert | definition label, space, model sys_id | UIBT-57 |

**Row 6: `sys_declarative_action_assignment`**

| Field | Real value | Set by |
|---|---|---|
| `sys_declarative_action_assignment.label` | `Approve` | G |
| `sys_declarative_action_assignment.action_name` | `approve` | G |
| `sys_declarative_action_assignment.declarative_action_type` | `uxf_client_action` | G |
| `sys_declarative_action_assignment.client_action` | sys_id of row 3 | G |
| `sys_declarative_action_assignment.model` | `035d270073151010c342d5fdbdf6a715` | G |
| `sys_declarative_action_assignment.table` | `global` | G |
| `sys_declarative_action_assignment.button_type` | `primary` | G |
| `sys_declarative_action_assignment.action_type` | `type` | G |
| `sys_declarative_action_assignment.active` | `true` | G |
| `sys_declarative_action_assignment.enabled` | `true` | G |
| `sys_declarative_action_assignment.enable_for_all_experiences` | `false` | G |
| `sys_declarative_action_assignment.experience_restricted` | `false` | G |
| `sys_declarative_action_assignment.specificity` | `1` | R |

The business rule that sets `specificity` adds four parts: [PDI]

- 1 if `sys_domain` has a value;
- 10 times the number of tables in the hierarchy of `table`, or 0 for `table` = `global`;
- 1 if `view` is set;
- 1 if `workspace` is set.

So a Form action on `incident` with a view gets `22`. [PDI]

**Warning: a commit does not compute `specificity`.** Always write `sys_declarative_action_assignment.specificity` in an update set file. [TEST] A Fluent install does not compute it either (test UIBT-226). [TEST] After the first install the field was empty on the assignment, on `sys_ux_form_action` and on `sys_ux_form_action_layout`. Write all three in the Fluent source.

- The business rule runs on a Table API insert and update. It does not run on an update set commit. The value in the file is stored as written (test UIBT-114). [TEST]
- One row with an EMPTY `specificity` empties the action bar of every form of that table. In the test, two such rows for `incident` removed all buttons of the incident record page, also Save. [TEST]
- The page shows no error. `syslog` holds the text: "formDeclarativeActions - For input string: \"\"". The form action query fails as a whole, because it cannot read the empty text as a number. [TEST]
- The fault lasted about two minutes on dev435256, until a Table API update of the two rows. That update made the platform compute `specificity` = 21. [TEST]
- Other workspaces were not checked in those minutes. The query is by table, so expect the fault on every form of the table. [UNSURE]

For a button on a workspace form, use model "Form" (`360935e9534723003eddddeeff7b127d`) and `form_position` = `action_bar`. [SHARE] Then another business rule runs after insert. It creates a `sys_ux_form_action` row and a `sys_ux_form_action_layout_item` row if none exists. [PDI] A generator that writes update set XML must write those two rows itself. The real Share example ships both. [SHARE] Test UIBT-114 proved it: a commit makes none of the helper rows. [TEST] The file must hold the `sys_ux_form_action` row, the `sys_ux_form_action_layout_item` row and the `sys_ux_m2m_action_layout_item` link row. With these three the buttons work. The payload field rows and the payload mapping row are not needed at runtime, for the Form model and for the List model (tests UIBT-114 and UIBT-107). [TEST] Without the link row a button does not show. On a Table API insert of the assignment, the platform makes both rows (tests UIBT-56 and UIBT-59). Do not write them again on that path. [TEST] A Fluent install makes none of these rows, also not on a later update of the assignment. Write the three rows in the source (test UIBT-226). [TEST] On that path `use_layout_items_only` stays as written, and the install adds no link rows for stock items. The fields `order`, `variant` and `table` of the link row stay as written too. [TEST] Test UIBT-57 confirmed the specificity value: `21` for a Form action on `incident` with a domain. [TEST] Test B1-18 confirmed all of this for a form save. The assignment got `specificity` 21. The platform made the `sys_ux_form_action` row with `specificity` 20. It made the layout item with `order` and `color` from the assignment. It made no link row. [TEST]

In a new workspace, a declarative form button needs two more things. The action configuration of the experience needs a `sys_ux_form_action_layout` row for the table. And a `sys_ux_m2m_action_layout_item` row must link the layout item to that layout. Without them the button did not show (test UIBT-56). [TEST] The platform stored the new layout with `use_layout_items_only` = `true` and specificity 30, although the test sent `false`. It also added 9 link rows for stock layout items, such as Save, Update and Delete. It refused a second link row for one item, by the rule "Abort duplicate actions on layout". [TEST]

A form button can also need a `sys_ux_m2m_action_layout_item` row. That row joins a layout item to a `sys_ux_form_action_layout` row. Two business rules fill it before insert. One copies `variant`, `order`, `display_type` and `icon` from the layout item. The other sets `sys_ux_m2m_action_layout_item.table` to the table of the layout, or to `global` when the row has no layout. [PDI] One speaker saw that the platform created this row with a table value that he had to correct. [VID C8KDDHUvNO8 6:38]

Test B1-18 confirmed the copy and answered question 34. [TEST] The link row form sent Order 0 and Variant None. On the insert the platform set `order` = 450, `variant` = `secondary` and `display_type` = `0` from the layout item. It set `table` = `incident` from the layout. So the copy also overwrites values that the writer sends. After the insert the link row wins:

| Layout item (`order`, `color`) | Link row (`order`, `variant`) | Button |
|---|---|---|
| 450, secondary | -200, primary | left of Save, primary |
| 900, primary-negative | -200, primary | no change |

Nothing syncs after the insert, in either direction. So a generator sets the final `order` and `variant` with an update of the link row. The values of the layout item and of the assignment are only defaults for new rows.

**Row 7: `sys_ux_addon_event_mapping`**

| Field | Real value | Set by |
|---|---|---|
| `sys_ux_addon_event_mapping.name` | `Task Mapping` | G |
| `sys_ux_addon_event_mapping.parent_macroponent` | sys_id of the page (row 2) | G |
| `sys_ux_addon_event_mapping.source_element_id` | `data_row_1`, the `elementId` of the component that shows the action. For the action bar of a record page, a speaker uses `ui_action_bar`. [VID FSf0qUo4qPQ 29:14] | G |
| `sys_ux_addon_event_mapping.source_da` | sys_id of row 6 | G |
| `sys_ux_addon_event_mapping.target_event` | sys_id of row 1 | G |
| `sys_ux_addon_event_mapping.target_payload_mapping` | the JSON below | G |
| `sys_ux_addon_event_mapping.active` | `true` | G |
| `sys_ux_addon_event_mapping.sys_domain` | `global` | G |

```json
{
  "type": "MAP_CONTAINER",
  "container": {
    "sysId": { "type": "EVENT_PAYLOAD_BINDING", "binding": { "address": ["sysId"] } },
    "table": { "type": "EVENT_PAYLOAD_BINDING", "binding": { "address": ["table"] } }
  }
}
```

UI Builder 30.1.12 has no place to make this row. Test B1-18 found no declarative action in any event list of the editor. The editor does not show the add-on mappings of a page. [TEST] The platform form of `sys_ux_addon_event_mapping` is the product path. A row saved on that form changed no other row. It was active at the next page load.

Without the `MAP_CONTAINER` wrapper nothing is passed. [VID Y8gfGxmj-zM 174:26] The payload key must be the same in the payload definition, in the event's `props` and in this JSON. [VID TyFm1DI_8qE 15:14]

**Extra rows for an experience-restricted action.** When `experience_restricted` is `true`, the action shows only in experiences that list it. That needs three more rows: [PDI]

1. `sys_ux_action_config` with `name` and `active` = `true`.
2. `sys_ux_m2m_action_assignment_action_config` with `action_assignment` = row 6 and `action_configuration` = the config.
3. `sys_ux_page_property` with `name` = `actionConfigId`, `type` = `string` and `value` = the config sys_id.

**Failure signs.** A declarative action with no add-on event mapping shows a button that does nothing. [VID OzUPW2h_PSo 13:44] A wrong `source_element_id` fails with no message. [VID FSf0qUo4qPQ 29:14] A mapping whose target event is not yet in the page's handled events also fails. [VID WISQjVQS7i4 4:41] After a change to these rows, speakers run `cache.do` and log in again. [VID lTDa8nFRvmU 13:55] Test B1-18 needed no cache flush: the action, the layout changes and the mapping were live at the next page load. [TEST] Test UIBT-57 confirms the first two signs. With the mapping inactive, or with a wrong `source_element_id`, the button did nothing and logged nothing. [TEST] With the mapping right, a click raised the page event, and the handler got `sysId` and `table`. The `source_element_id` on the form was `ui_action_bar`. [TEST]

**Action bar rules, tested (tests UIBT-126 and UIBT-127).** [TEST] Chapter 10, sections 10.4.6, 10.9.5, 10.10.1 and 10.16, has the detail.

| Subject | Rule |
|---|---|
| `sys_declarative_action_assignment.specificity` on insert | 10 x table depth + 1, plus 1 for a `view`, plus 1 for a `workspace`. Stored values: 1 (`global`), 11 (`task`), 21 (`incident`), 22 (with a view), 22 (with a workspace), 23 (both), 51 (`cmdb_ci_server`). |
| `sys_ux_form_action.specificity` | 10 x table depth: 0, 10, 20, 50. |
| `sys_ux_form_action_layout.specificity` | 10 x (table depth + 1): 20 for `task`, 30 for `incident`. |
| Which assignment shows | Of several rows with one `action_name`, the highest `specificity` wins. The others are dropped. |
| Which layout is used | The highest `specificity`, then the lowest `order`. Only ONE layout is used. Layouts are not merged. |
| A new layout | Stored with `use_layout_items_only` = `true`, whatever is sent. The platform adds link rows for stock items: 5 for `task`, 8 for `incident`. |
| `use_layout_items_only` = `false` | Workspace UI actions (`form_button_v2`) join the bar with no link row. A declarative form action needs a link row in every case. |
| A new link row by Table API | The platform overwrites `order`, `variant` and `table` with the values of the layout item and the layout. Set them with a PATCH after the insert. |
| `format_for_configurable_workspace` | It only decides whether the platform makes the helper rows (`sys_ux_form_action` and the layout item). A UI action without the flag shows when the rows are written by hand. |
| Cache | A PATCH of `active` on an assignment or a form action took three to five minutes to show. Link row and layout `active` changes showed at the next page load. |
| Tokens | A token needs a model field row on the Form model. `{{table}}`, `{{sysId}}`, `{{isNewRecord}}`, `{{query}}` and `{{view}}` are filled. `{{sys_id}}`, `{{number}}` and an invented token arrive as text. |
| Server script redirect | `action.setRedirectURL(current)` opens the record (`redirect.type` `TABLE`). A URL text gives `NOT_FOUND` and nothing happens. `gs.setRedirect(url)` does nothing in the workspace and redirects the next classic page of the session. |
| An event outside `handled_events` | A mapping to it kills only its own button. The page and the other buttons work. |
| `workspace` on an assignment | It references `sys_aw_master_config`. Such a row does not show in a UI Builder workspace. |
| Empty `declarative_action_type` | A Table API POST stores `server_script` in its place. After a PATCH to empty, the form shows no button. |
| Core UI | A Form-model declarative action does not show on the classic form, also with `experience_restricted` = `false`. |

The three extra rows for an experience-restricted action are right. In test UIBT-58 a restricted list action showed only in the test workspace. That action ran a server script, because the list page is a platform page. [TEST]

**A UXF client action on a list (test UIBT-58b).** Set F works for the List model too. The list must sit on a custom page with a List component. In the test a click raised the page event with `sysIds` and `table`, at the first try. [TEST] Four rules apply to a list:

1. The payload tokens are `{{table}}` and `{{sysIds}}`. The `payload_template` of the test is below. The test selected one row. Test UIBT-125 selected two and three rows. `sysIds` is then one string: the sys_ids joined by commas with no space, in row order. [TEST]
2. `sys_ux_addon_event_mapping.source_element_id` is the `elementId` of the List component on the page. In the test it was `list_1`. [TEST]
3. The List component needs the property `actionConfigId` with the sys_id of the action configuration. Then it shows an experience-restricted action. The test wrote a literal. Stock pages bind the property to the page property. [TEST]
4. The action assignment had `record_selection_required` = `true`. The action showed in the "More Actions" menu of the list header. [TEST]

```json
{ "table": "{{table}}", "sysIds": "{{sysIds}}" }
```

On the insert the platform made the two payload field rows and the payload mapping row. It made no `sys_ux_form_action` row, because the model is List. [TEST] A second action in the same action configuration needs only one extra row: the `sys_ux_m2m_action_assignment_action_config` row. [TEST] The handler payload held one more key, `__uxfCompositionElId`. Its value was the sys_id of the `sys_ux_screen` row. [TEST]

On the platform list page of the same workspace the same button showed. A click did nothing: no notification and no console message. The add-on event mapping names one page in `parent_macroponent`, and the platform list page is not that page. [TEST] So a generator must put the list on its own page.

**One link is not explained.** No row in the real apps ties `action_key` to the `sys_ux_event`. The add-on event mapping joins the action to the event, so `action_key` may only be a label for the client. [GH] Test UIBT-57 settles it: `action_key` ties nothing. The add-on event mapping is the only link. [TEST] Test B1-18 confirmed it on a form save. Its key `UIBM_S18_ACTION` matched no other value, and the chain worked. [TEST]

### 18.6.7 Set G: a custom theme

A theme is a set of style values for an experience or for the whole Next Experience shell. Two record models exist. An older one keeps the values in `sys_ux_theme.theme`. A newer one keeps them in `sys_ux_style` rows. [SHARE] [PDI]

**G1: a workspace theme (older model).** Source: two exported apps. [GH] [SHARE]

| Order | Table | Fields to set |
|---|---|---|
| 1 | `sys_ux_theme` | `name` = `Light Theme`, `active` = `true`, `parent` = `a309795273230010fd843c78caf6a724` ("Default"), `theme` = the JSON below, `sys_domain` = `global` |
| 2 | `m2m_app_config_theme` | `ux_app_configuration` = the app config, `theme` = row 1, `order` = `0`, `applicability` = empty or an audience, `sys_domain` = `global` |

```json
{
  "--now-color--primary-0": "227, 235, 237",
  "--now-color--primary-1": "71, 123, 138",
  "--now-color--primary-2": "53, 92, 104",
  "--now-color--primary-3": "36, 62, 69",
  "--now-button--border-radius": "4px",
  "--now-card--border-radius": "4px"
}
```

The JSON is flat. Colours are three numbers for red, green and blue. [GH] A theme with an empty `theme` field and a `parent` takes every value from the parent. [GH]

A logo adds two rows: a `sys_ux_theme_asset` with `category` = `image`, and a `sys_ux_theme_m2m_asset` with `properties` = `{"position": "header_logo"}`. The image is an attachment. Its `sys_attachment` and `sys_attachment_doc` elements sit inside the same `record_update` element. [SHARE] A generator that cannot write attachment parts cannot ship a logo as update set XML.

Test UIBT-63 proved the two logo rows and the attachment. [TEST] It wrote the rows through the Table API and the image through the Attachment API. The asset row had `name` and `category` = `image`. The attachment was one `sys_attachment` row with `table_name` = `sys_ux_theme_asset` and `table_sys_id` = the asset. The image of 296 bytes had two `sys_attachment_doc` rows. The page loaded the image from `/uxta/<sys_ux_theme_asset sys_id>.assetx`. [TEST] Test UIBT-107 imported the same logo as update set XML. [TEST] The attachment goes in as three more elements in the payload of the asset row, after the record element. After the commit, `/uxta/<asset>.assetx` answered 200 with `image/svg+xml` and 296 bytes. The stored attachment got `state` = `available`, although the payload said `pending`. The shape is:

```xml
<record_update sys_domain="global" table="sys_ux_theme_asset">
  <sys_ux_theme_asset action="INSERT_OR_UPDATE"> ... </sys_ux_theme_asset>
  <sys_attachment action="INSERT_OR_UPDATE"> ... table_name, table_sys_id = the asset ... </sys_attachment>
  <sys_attachment_doc action="INSERT_OR_UPDATE"> data (base64), length, position 0 ... </sys_attachment_doc>
  <sys_attachment_doc action="INSERT_OR_UPDATE"> data (base64), length, position 1 ... </sys_attachment_doc>
</record_update>
```

The file `tests/uibt/UIBT-107/result.md` lists every field of the three elements. Stock rows write `properties` with line breaks. Another stock position is `favicon`. [PDI]

Test UIBT-62 wrote the two rows of G1 for a workspace inside the Unified Navigation shell. The rows were stored, but no style changed. The page reported `resolvedThemeId` = the theme "Coral". That theme comes from the `m2m_app_theme` row of the shell. So the shell theme wins there, and the `m2m_app_config_theme` row had no visible effect. [TEST]

**Where G1 has an effect.** A follow-up of test UIBT-62 and test UIBT-63 found the cause on 2026-11-28. [TEST] Every page loads one theme stylesheet. The request is one URL; it is shown here on three lines.

```text
/$uxappimmutables.do?sysparm_request_type=ux_theme
  &sysparm_app_config_sys_id=<app config>&sysparm_app_sys_id=<parent app>
  &sysparm_page_registry=<registry>&uxpcb=<cache key>&deviceAdaptiveStyles=true
```

The value of `sysparm_app_sys_id` is `sys_ux_page_registry.parent_app`. When `parent_app` is set, the instance serves the theme of the parent app. When `parent_app` is empty, the instance serves the theme of the `m2m_app_config_theme` row. The two tests gave four cases. [TEST]

| `root_macroponent` | `parent_app` | What the page showed |
|---|---|---|
| Workspace App Shell | Unified Navigation app shell | The page is inside the frame. The theme is Coral. The G1 rows have no effect (test UIBT-62). |
| Workspace App Shell, or Portal App Shell (Deprecated) | UXR Base Unified App, filled on insert | The page is outside the frame and has no styles at all. That app has no theme. No logo shows. |
| Workspace App Shell | empty, by a PATCH after the insert | The page is still inside the Unified Navigation frame. The theme is Coral. No logo shows. |
| Portal App Shell (Deprecated) | empty, by a PATCH after the insert | The page is served alone. The G1 colours, the border radius and the logo show. |

The result of test UIBT-62 is not a cache effect. The follow-up asked for the stylesheet URL of the workspace with an empty `sysparm_app_sys_id`. The answer held the colours and the border radius of "UIBM T62 Theme". The answer was the same with and without the cache key `uxpcb`. A hard reload of the page changed nothing. No URL form opened the workspace outside the frame. [TEST] The follow-up ran no cache flush.

Stock workspaces behave the same. Service Graph Workspace, CMDB Workspace and Request App Workspace each have an `m2m_app_config_theme` row. Their pages report Coral too. [PDI] So this is the normal state of a workspace inside the Unified Navigation shell. Two stock experiences are served with an empty parent app and use their own theme: "Document Permalink" (`/now/documents`) and "NOW Form Builder Preview" (`/now/preview/form`). [PDI]

So set G1 is right as printed. Its colours and border radius applied in the fourth case. [TEST] But G1 and a logo show only when `parent_app` is empty and the page is served alone. In the tests that was the Portal App Shell (Deprecated) only. On the Workspace App Shell the logo never showed. [TEST] Tests UIBT-60 (set G3) and UIBT-61 (set G2) first stored their rows only. On 2026-11-28 both ran in full at runtime, in batch H-shell-themes. [TEST] Parts G2 and G3 below give the results.

**Two G1 rows on one experience.** The follow-up of test UIBT-63 put a second `m2m_app_config_theme` row on a Portal App Shell experience with an empty `parent_app`. [TEST] The row with the lowest `m2m_app_config_theme.order` gave the whole theme. The instance did not use the other row, and the two themes did not merge. So write one row for each experience. With two rows, give the wanted theme the lowest `order`.

**G2: a shell theme (newer model).** Source: four Share theme sets. [SHARE] All are in Global scope.

| Order | Table | Fields to set |
|---|---|---|
| 1 | `sys_ux_theme` | `name`, `description`, `active` = `true`. `parent` and `theme` stay empty. `sys_domain` = `global` |
| 2 | `sys_ux_style` | `name`, `type` = `variant` or `core`, `style` = JSON text, `sys_domain` = `global` |
| 3 | `m2m_theme_style` | `theme` = row 1, `style` = row 2 or a stock style, `order`, `sys_domain` = `global` |
| 4 | `m2m_app_theme` | `ux_app` = `c86a62e2c7022010099a308dc7c26022` (Unified Navigation app shell), `theme` = row 1, `order` |

Row 4 is new in this revision. The Share sets use a `sys_properties` row in its place: `name` = `glide.ui.polaris.theme.custom`, `value` = sys_id of row 1, `type` = `string`. [SHARE] Test UIBT-61 wrote that property on dev435256, and nothing changed. [TEST] The property is the old way. The documents say that the instance reads it only when `m2m_app_theme` is empty. [DOC] On this release the table has two stock rows. The case of an empty table is not tested. [UNSURE] A Share theme set of 2022 confirms set G2 from the other side. It has rows 1 to 3 only. It was committed on 2026-11-28 with 0 preview problems, and it had no effect: nothing links the theme to the shell. [TEST] So write row 4 when the theme is meant to be used.

Test UIBT-61 proved row 4 with this Table API body. [TEST]

```json
{
  "ux_app": "c86a62e2c7022010099a308dc7c26022",
  "theme": "26ade7a0767644bcb72483114e046833",
  "order": "2"
}
```

What the test showed for G2: [TEST]

- One `m2m_app_theme` row applies the theme to the whole Unified Navigation shell. No property and no preference is needed.
- The row with the lowest `m2m_app_theme.order` is the default theme for all users. The stock rows are Coral at 0 and Polaris at 1. An `order` of -1 made the custom theme the default.
- At a higher `order` the theme is only a choice in Preferences > Theme. `m2m_app_theme.order` is also the order of the tiles there.
- A user preference `glide.ui.polaris.theme` beats `m2m_app_theme.order`, but only for a published theme.
- The running session does not read a `sys_user_preference` row that the Table API wrote. A choice in the Preferences dialog works at once.
- No login, no hard reload and no cache flush is needed. The next theme request has the new theme.
- The test theme had one more core style at `m2m_theme_style.order` = 100. Its `style` value was `{"properties":{...}}` with four hooks. A hook name of our own was served unchanged.

The test ran as `admin` only. It ran no update set import and set no audience. After the test the shell was set back to Coral. Chapter 11, section 11.13.11, has the step table and a figure.

The smallest style value in the sources is one that a script builds. The Share theme generator writes this object into `sys_ux_style.style` from three colour properties. The numbers below are those property values as RGB. [SHARE] No exported record holds this exact value.

```json
{
  "isDark": "false",
  "base": {
    "--now-color--neutral": "0,177,46",
    "--now-color--primary": "0,53,168",
    "--now-color--secondary": "207,13,0",
    "--now-color_chrome--brand": "0,53,168"
  },
  "properties": {
    "--now-color_brand--neutral": "0,177,46",
    "--now-color_brand--primary": "0,53,168",
    "--now-color_brand--secondary": "207,13,0"
  }
}
```

Rules:

- `properties` is the only key that every real style has. `isDark` is a string, not a boolean. [SHARE]
- A custom shell theme also links the stock core styles with `m2m_theme_style` rows at `order` = `0`. This worked as printed for both test themes (tests UIBT-61 and B1-19). [TEST] The stock ids are: Colors `a197a38107b03010e03948f78ad30059`, Typography `a60c45a507203010e03948f78ad300c0`, Shape and Form `fc48238107b03010e03948f78ad30079`, Imagery `eca0305507b03010e03948f78ad3009c`. [SHARE] [PDI]
- A theme with core styles only still got a tile in Preferences > Theme, and the Theme tab stayed (tests UIBT-60 and B1-19). [TEST] Four themes were published at that time. A speaker says that a theme needs at least one variant style, or the theme picker goes away. [VID pp3gekZJ1ok 0:48] The case of exactly one published theme is not tested.
- For the same hook, the style with the highest `m2m_theme_style.order` wins. The styles of one theme merge hook by hook (test B1-19). [TEST]
- Do not give two rows the same `order`. In single samples the newer row won a tie. Do not rely on it. [TEST]
- Invalid style JSON gives a white screen. [VID zuITYAOBlUU 16:34]
- Do not write into a theme that Theme Builder owns. The next change in Theme Builder overwrites it. [VID GfCCcR7gVoI 38:35]

**G3: the smallest theme change.** Add one variant to the stock theme. This needs two rows: one `sys_ux_style` with `type` = `variant`, and one `m2m_theme_style` with `theme` = `31bf91ae07203010e03948f78ad30095`. [SHARE] It needs no property. This is the best first theme test.

Test UIBT-60 proved that the two rows are enough. [TEST] It linked the variant to the published custom theme of UIBT-61, not to the stock theme, to leave stock rows untouched. The `style` value was the JSON of G2 above. The `m2m_theme_style.order` was 100. The results:

- The tile of the theme in Preferences > Theme showed a second swatch. Its tooltip is `sys_ux_style.name`.
- A click applied the variant at once, with no reload.
- The server turned the `base` seed `--now-color--primary` into the shades `--now-color--primary-0` to `-3`.
- The variant won over a core style for the same hook at the same `order`. This is one sample.
- The dialog wrote the preferences `glide.ui.polaris.theme` and `glide.ui.polaris.theme.variant`. It deletes and inserts both rows on every choice.

The variant shows only for a theme that has an `m2m_app_theme` row. The test did not run against the stock Polaris theme.

### 18.6.8 Rows that a generator can skip

Real exports hold rows that look like page rows but are not needed for a new page. A generator should know them and leave them out. All rows: [GH].

| Table | What the row is | Why a generator skips it |
|---|---|---|
| `sys_ux_diagnostic_rule_dismiss` | A record that the author dismissed a UI Builder warning. Fields: `table_name`, `target_id` (the page), `dismiss_targets` (JSON). | It records an editor choice. The page does not need it. |
| `sys_ux_route_permission` | A share list for one route. Fields: `route`, `type` (`read` or `write`), `users`, `groups`, `roles`, `active`. | The two rows seen belong to a dashboard that a user made. That route has an empty `app_config` and a generated `route_type`. It is not a page route of an experience. The meaning of an empty `read` row is not known. [UNSURE] On a normal page route the rows have no effect at all, empty or filled (test UIBT-142). [TEST] |
| `sys_claim` | A sibling element of the record in newer exports. Fields include `claim_owner_scope`, `claim_timestamp` and `metadata_update_name`. | The platform writes it. All 31 records of one late-2025 app carry it. The release that added it is not stated. [UNSURE] |
| `sys_ux_lib_asset` with no component row | Build output of a React UI page. The name has the form `<scope>/<page>/main.js`. A `sn_glider_source_artifact` row links it. | It belongs to a `sys_ui_page`, not to UI Builder. Do not read every `sys_ux_lib_asset` row as a component asset. |
| `sys_aw_master_config`, `sys_aw_module`, `sys_aw_renderer`, `sys_aw_list_category`, `sys_aw_new_menu_item` | The record model of the old Agent Workspace. | The tables of set E replaced it. Recognise it and skip it. |
| `sys_uib_screen_test_values` with no route | A test values row that points at a screen collection with no route. | It is a leftover. The export has no check for such rows. |

One more group needs care: rows that a template copy brings along. The Cafeteria author used "Copy contents of the page" on two platform templates. The copy made new sys_ids for the page and for each client script. It also copied `sys_ux_addon_event_mapping` rows and nested routes into the app. [GH] Three things in the copy still point at the platform:

- the `source_da` of the copied add-on event mappings;
- the `screen_type` of the copied nested routes, and on one route the `app_config` of Service Operations Workspace;
- the relay event names, which keep the sys_id of the template.

So a generator should not use a template copy as a clean pattern for its own rows. It should take the page JSON from the copy and write the rows around it by the sets of this section.

## 18.7 Identity and naming rules

### 18.7.1 Metadata fields on every row

Every main UX table extends `sys_metadata`. Most do so directly. Two do so through a parent: `sys_ux_data_broker_transform` extends `sys_ux_data_broker_simple`, and `sys_declarative_action_payload_field` extends `var_dictionary`. [PDI] So each row carries the fields below. They stand in alphabetical order with all other fields. Fields that sort after `sys_` (such as `type`, `table`, `title`, `unique_name`, `value`) follow them, and `sys_domain`, `sys_domain_path` and `sys_overrides` stand inside the run. [SHARE] [GH]

| Field | Value to write | Evidence |
|---|---|---|
| `sys_class_name` | the table name, for example `sys_ux_screen` | [TEST] |
| `sys_created_by` | a user name, for example `admin` | [SHARE] |
| `sys_created_on` | `YYYY-MM-DD HH:MM:SS` | [SHARE] |
| `sys_id` | 32 characters | [TEST] |
| `sys_mod_count` | `0` | [SHARE] |
| `sys_name` | the display value of the row. See 18.7.3. | [TEST] |
| `sys_package` | the same record as `sys_scope`. See 18.10. | [TEST] |
| `sys_policy` | empty | [TEST] |
| `sys_scope` | `global`, or the sys_id of the app. See 18.10. | [TEST] |
| `sys_update_name` | `<table>_<sys_id>` | [TEST] |
| `sys_updated_by` | a user name | [SHARE] |
| `sys_updated_on` | `YYYY-MM-DD HH:MM:SS` | [SHARE] |

Tables with domain separation add `sys_domain` = `global` and a `sys_domain_path`. Among the tables of section 18.6 these are `sys_ux_screen`, `sys_ux_page_property`, `sys_ux_addon_event_mapping`, `sys_ux_list`, `sys_ux_list_category`, `sys_ux_applicability`, `sys_declarative_action_assignment`, `m2m_app_config_theme`, `sys_ux_theme`, `sys_ux_style` and `m2m_theme_style`. [SHARE] The value of `sys_domain_path` differs by table: `/` on `sys_ux_screen` and `global` on `sys_ux_page_property` in our test. [TEST]

Not every real file holds all 12 fields. A reader of real exports must allow for two gaps.

- `sys_declarative_action_payload_field` payloads have no `sys_mod_count`. This holds for all 4 Share payloads and for 34 of 58 repository files. [SHARE] [GH]
- Many source control files leave out `sys_mod_count`, `sys_updated_by` and `sys_updated_on`. 16 payload field files also have no `sys_id` element. [GH] Take the id from `sys_update_name` or from the file name. Ignore these fields in a comparison.

### 18.7.2 sys_id generation

- Write 32 lower-case hexadecimal characters. Every sys_id in our tests has this form. [TEST]
- The value needs no pattern. The Fluent build makes its own ids, such as `4a8d8a1ea1ee461287561c172073c295`, and the instance accepts them. [TEST]
- Make each id once and use it in every place. One page id can appear in six places: the row itself, `sys_update_name`, `sys_ux_screen.macroponent`, `sys_ux_client_script.macroponent`, a relay event name and `sys_ux_addon_event_mapping.parent_macroponent`. [SHARE]
- Use fresh ids for each test import. The Flow Designer project saw preview collisions when it imported a changed record under an old id. [TEST] Test UIBT-00e tested the same case for UX rows. A changed row under an old sys_id collides in the preview, unless `update_guid_history` names the earlier `update_guid` (section 18.9.7). [TEST]
- Do not reuse an id from an example in this book for a new row. Platform ids in section 18.5 are the exception: they must be copied exactly.
- Rows of a custom component are a second exception. The component CLI computes their sys_ids as md5 hashes of the component tag (section 18.3.6). [NPM] [TEST] So a page that names a custom component must use the computed id, not a fresh one. A hand-made node with the computed id rendered in a test. [TEST]

### 18.7.3 `sys_update_name` and `sys_name`

`sys_update_name` is `<table>_<sys_id>` for every row in every UX table. No scope appears in it. For a broker the table is the class table: `sys_ux_data_broker_transform_<sys_id>`. [PDI] The same text is the `sys_update_xml.name` of the row. [SHARE] When a payload has no `sys_update_name`, the commit computes `<table>_<sys_id>`. When the payload has another text, the record keeps that text (test UIBT-105). [TEST] So write `<table>_<sys_id>` or leave the element out.

`sys_name` is the plain display value with no scope in front. [PDI]

| Table | `sys_name` equals | Evidence |
|---|---|---|
| `sys_ux_page_registry` | `title` | [TEST] |
| `sys_ux_app_config` | `name` | [TEST] |
| `sys_ux_app_route` | `name` | [TEST] |
| `sys_ux_screen_type` | `name` | [TEST] |
| `sys_ux_screen` | `name` | [TEST] |
| `sys_ux_macroponent` | `name` | [TEST] |
| `sys_ux_page_property` | `name` | [TEST] |
| `sys_security_acl` | `name` | [TEST] |
| `sys_security_acl_role` | `<ACL name>.<role name>` | [TEST] |
| `sys_ux_data_broker_transform` | `name` | [SHARE] |
| `sys_uib_screen_test_values` | no value | [TEST] |
| `sys_ux_event` | `label`, not `event_name` (515 of 526 rows) | [SHARE] [GH] |
| `sys_ux_client_script`, `sys_ux_client_script_include` | `name` | [SHARE] [GH] |
| `sys_ux_list`, `sys_ux_list_category` | `title` | [SHARE] [GH] |
| `sys_ux_list_menu_config`, `sys_ux_applicability`, `sys_ux_addon_event_mapping`, `sys_ux_theme`, `sys_ux_style` | `name` | [SHARE] [GH] |
| `sys_declarative_action_assignment` | `action_name` (40 of 42 rows; 2 rows are empty) | [SHARE] [GH] |
| `sys_declarative_action_payload_definition`, `sys_declarative_action_payload_mapping` | `label` | [SHARE] [GH] |
| `sys_declarative_action_payload_field` | `label`, which equals `element` on 61 of 62 rows | [SHARE] [GH] |
| every m2m table: `m2m_app_config_theme`, `m2m_theme_style`, `sys_ux_applicability_m2m_list`, `sys_ux_applicability_m2m_screen`, `sys_ux_registry_m2m_category`, `sys_ux_m2m_action_layout_item`, `sys_ux_m2m_action_assignment_action_config` | no value | [SHARE] [GH] |

### 18.7.4 `api_name`

Three tables have an `api_name` field. Its form is `<scope string>.<name>`. [PDI]

| Table.field | Example | Who fills it |
|---|---|---|
| `sys_ux_data_broker.api_name` (all broker classes) | `global.Rest API`, `x_1738992_forge.Run Code Search` | A business rule before insert and update, when `name` changes. [PDI] Not filled by a Fluent install. [TEST] Not filled by an update set commit. [TEST] |
| `sys_ux_client_script_include.api_name` | `x_906694_uibm_a.UIBMProbeInclude` | A calculated field (`sys_dictionary.virtual` = `true`). A read shows a written value, else `<scope>.<name>`. A commit and a Fluent install store nothing unless the source writes the value. Only a Table API insert stores a value that nobody wrote (test UIBT-226). [TEST] |
| `sys_ux_applicability.api_name` | `global.UIBM GlobalApp Audience` | A calculated field too: a read computes `scope + "." + name`. A commit and a Fluent install store nothing. A Table API insert stores the value (test UIBT-226). [TEST] |

The scope string is `sys_scope.scope`. For a named app in global scope it is `global`. [TEST] So such an app shares its name space with true Global rows.

The older text said that the instance fills the last two fields "even at install". That was a wrong reading of a read. Test UIBT-226 showed it: the query `api_nameISEMPTY` finds the installed rows, and `api_name=<the shown value>` finds none. [TEST] The same is true for the commit rows of test UIBT-116. So write `api_name` on an include in every file and source. Two includes with an empty stored column can show one `api_name`. [TEST] Whether a page finds an include or an audience by a computed name is not tested. [UNSURE]

A client script imports an include by this name: `imports["global.CodeNowUtils"]()`. [SHARE] The script row must also list the include's sys_id in `sys_ux_client_script.includes`. [SHARE] So the generator needs both the name and the id.

The business rule sets the value only when `name` changes. A later change of scope does not update it. On the PDI, 68 brokers have an `api_name` prefix that differs from their current scope. [PDI]

Give each broker in one scope its own name. Real exports hold `api_name` values with `_2`, `_3` at the end for brokers that share a name (Chapter 5, section 5.3.3). One example is `x_895127_freelance.Get approver sysId_2`. [GH] 114 of 229 exported broker rows have such a suffix. The business rule does not add it. [PDI] Test UIBT-108 confirms this and adds one fact: `sys_ux_data_broker.api_name` has a unique index (`sys_dictionary.unique` = `true`). [TEST] A second broker with the same name in one scope is refused. The Table API answers 403, and the form makes no row. The rule writes `<scope>.<name>` with no number, so the second row would get the same value. A commit does not run the rule. So a file can hold two brokers with an empty `api_name`, and both go in. What writes `_2` is still not known. It is not the Table API, not the form and not a commit. [UNSURE]

### 18.7.5 `sys_ux_page_property.unique_name`

A business rule sets this field before insert and update. We read its script on the PDI. [PDI] The rule is:

- no route: `<source>.<page sys_id>.root.<sys_domain>.<name>`
- with a route: `<source>.<page sys_id>.route.<sys_domain>.<name>.<route sys_id>`

`<source>` is `sys_scope.source` of the row. `<page sys_id>` is `sys_ux_page_property.page`. `<route sys_id>` is `sys_ux_page_property.route`.

The script has one exception. When `name` itself starts with `<source>.<page sys_id>.`, the rule writes no prefix. Then `unique_name` is only `root.<sys_domain>.<name>` or the route form. [PDI]

The same rule handles the type `choicelist`. For that type it copies `sys_ux_page_property.choices` into `value`. For every other type it clears `choices`. [PDI]

| Case | Value seen | Evidence |
|---|---|---|
| `x_` scope | `x_906694_tt10.2ae1f47183f01310d6401665eeaad345.root.global.chrome_header` | [TEST] |
| Global | `global.aea27cf183f01310d6401665eeaad3a8.root.global.chrome_header` | [TEST] |
| Named app in global scope, made on an instance | `290619ac8348d21065c89470ceaad30b.30a1bdf88300561065c89470ceaad368.root.global.chrome_footer` | [SHARE] |
| Older rows | `global.229caa1397b43110059cbfb3f153afaf.root.chrome_footer` (no domain part) | [SHARE] |

Two points follow from the script.

- The `global` after `root` is the domain, not the scope. [PDI]
- The first part is `sys_scope.source`, not `sys_scope.scope`. A named global app that was made on an instance has its own sys_id in `sys_app.source`. [SHARE] Our Fluent-made named global app has `source` = `global`. [TEST] So the first part differs between these two kinds of named global app. Test T12/A-named of prompt v1.0 (2026-11-29) shows what a wrong guess does. The model wrote the app sys_id as the first part for that Fluent-made app. The commit stored the value as written, while a row that the platform filled in the same app reads `global.<page sys_id>...`. The runtime and UI Builder showed no problem (`tests/prompt-v1/T12/A-named/result.md`). [TEST] So read `sys_app.source` before writing; do not default it.

The field stayed empty on all eight rows of each Fluent install. [TEST] It also stayed empty on both rows after an update set commit. [TEST] That page still rendered, and UI Builder opened the experience and added nothing. [TEST] So an empty value did no harm that we saw. Write it anyway.

### 18.7.6 Ids inside the JSON

| Id | Where | Rule | Evidence |
|---|---|---|---|
| `elementId` | each `composition` node | Unique on the page. Builder form: component name, underscore, number (`heading_1`, `button_1`). Letters, digits and underscores. | [SHARE] [VID o_B8bIiOTOU 31:41] |
| `elementId` of a data resource | each `data` entry | Unique on the page. Builder form: type in snake case plus a number (`look_up_records_1`, `rest_api_1`). Scripts use it as `api.data.<id>`. | [SHARE] [VID EkVXnbJxhko 19:04] |
| `eventMappingId`, `targetId` | each mapping and target | Free strings. Unique in the page is the safe choice. | [SHARE] |
| `id` of a prop or state entry | `props[]`, `state_properties[]` | Present only in newer files. Free string. | [SHARE] |
| tab item `id` | viewport `items[]` | The child node for the tab has this value as `elementId` or `slot`. | [SHARE] [GH] |
| `bundleInstanceId` | `bundles[]`, `bundleLink` | Joins the members of one bundle. | [SHARE] |

Element ids are used outside the page as plain text. `layout.items[].element_id` names them. `sys_ux_app_route.parent_macroponent_composition_element_id` names a viewport. `sys_ux_addon_event_mapping.source_element_id` names an action source. [GH] Nothing updates these when an id changes. [VID lTDa8nFRvmU 12:16] Two components with the same id are a health warning in the Inspector. [VID n42MzQjMXF4 1:38]

### 18.7.7 Names with rules

| Name | Rule | Evidence |
|---|---|---|
| `sys_ux_page_registry.path` | Must match `^\/?[\w$\-+!*'(),]+(\/?[\w$\-+!*'(),]+)*\/?$`. No part may be a reserved route. | [PDI] business rule "Abort If UX App Path Invalid" |
| `sys_ux_page_registry.path` | Unique on the instance. It may not equal another path. It also may not equal another path with the last part removed, and the other way round. The rule runs when `path` changes. | [PDI] business rule "Enforce unique URL path" |
| `sys_ux_page_registry.path` | The number of parts between `/` has a maximum. The rule takes the number from the platform call `UxFrameworkScriptables.getMaxDepthForBaseURLPath()`. The script does not show the number. Its message is `The URL path exceeds allowed max depth of {0}`. Test UIBT-138 found the number: the maximum is 2 parts. A path with 2 parts was stored. A path with 3 parts got HTTP 403. | [PDI] business rule "Check base url path depth"; [TEST] test UIBT-138 |
| `sys_ux_app_route.route_type` | The URL part of the page. Lower case with hyphen or underscore in real rows. | [SHARE] |
| Route `record` with `table,sysId` | List navigation expects this route name and these parameters. | [VID yZVH38ikxcg 5:58] |
| URL parameter names | Camel case, letters and digits. `sysId` = `-1` means a new record. | [VID jPsoEgePh_I 16:14] [GH] |
| `sys_ux_event.event_name` | Unique in its scope. Upper case in real rows, often `COMPONENT#EVENT`. One speaker had to remove an apostrophe from a handled event name before the mapping worked. [VID gIePb4VuGaY 31:45] | [PDI] |
| Relay event | `<EVENT_NAME>_RELAY_<page sys_id>`. Label: "<label of the relayed event> Relay (<variant name>)". Two are usual on a page: `NAV_ITEM_SELECTED_RELAY` (label "Link to destination Relay", older "Nav Item Selected Relay") and `MODAL_SELECTED_RELAY` (label "Open or close modal dialog Relay", older "Toggle Modal Relay"). At least 15 other relay names occur, such as `CONTENT_UPDATED_RELAY`, `GLIDE_FORM_1_SAVE_RELAY`, `SET_NAV_URL_RELAY` and `OPEN_URL_RELAY`. On UI Builder 30.1.12 the first label is "Open page or URL Relay (<page name>)". The relay of a shell data resource operation is `<RESOURCE_ID>_<OPERATION>_RELAY_<page sys_id>` (test B1-07). | [TEST] B1-07 [SHARE] [GH] |
| Event api name | `<scope string>.<event_name>`. Not stored on the row. | [SHARE] |
| `sys_ux_client_script.name` | Free. For a scripted property: `<elementId>/<property>`. | [SHARE] |
| `sys_ux_screen.name` | Default form `<page name> default`. | [TEST] |
| `sys_ux_macroponent.name` | The variant name. Many pages share a name such as "Record". Refer to a page by sys_id only. | [VID P5yXGymOZPk 4:19] |
| `sys_declarative_action_assignment.action_name` | Lower case. Unique per form, or entries overwrite each other. | [VID 5UDDrgZcWqs 1:50] |
| Role names in audiences | Lower case. Matching is case sensitive. | [VID tEdB-0AZzyU 34:40] |

A rename of a screen can rename its page. A business rule copies `sys_ux_screen.name` to the macroponent when only one screen uses it. The rule skips pages of the type `shared-page`. [PDI]

### 18.7.8 URL prefix and route ACL name by scope

`sys_ux_page_registry.path` never holds the prefix. The URL prefix follows the scope string of the registry row. [TEST] The ACL name has its own two rules, given below the table.

| Scope of the registry row | URL | Route ACL name | Evidence |
|---|---|---|---|
| Global (`sys_scope` = `global`) | `/now/<path>/<route_type>` | `now.<path>.*` | [TEST] |
| Named app, scope string `global` | `/now/<path>/<route_type>` | no ACL was made in our test. The page falls under `*` (test UIBT-106). | [TEST] |
| `x_906694_tt10` | `/x/906694/<path>/<route_type>` | `x.906694.<path>.*`. A wrong-prefix control proved it: `now.<path>.*` is ignored there (test UIBT-112). | [TEST] |
| `x_906694_uibm_a` (Fluent) | `/x/906694/<path>/<route_type>`. `/now/<path>` gave "The page you are looking for could not be found." | no ACL was made in our test | [TEST] |
| `x_906694_uibm_tf` (Fluent, with `Acl()`) | `/x/906694/<path>/<route_type>` | `x.906694.<path>.*`. It works at run time (test UIBT-106). | [TEST] |
| One route, any scope | the same URL | `<prefix>.<path>.<route_type>`. It decides alone for its route (test UIBT-112). | [TEST] |
| `sn_` store apps | `/now/<path>/...` | `now.<path>.*` | [PDI] |

Only the vendor code is in the URL. The app part of the scope name is not. So two apps of one vendor share one URL name space. [TEST] The `/now/` space and the `/x/<vendor>/` space are separate. The prompt v1.0 tests of 2026-11-29 gave a Global registry and an `x_906694_` registry the same `path` in ten tests. Each URL served its own experience, and nothing clashed (`tests/prompt-v1/T10/C/result.md`). [TEST]

The platform builds the ACL name in two places. The two use different inputs.

**Rule 1: create time.** UI Builder creates an experience through the script include `sn_uibtk_api.Experience` (sys_id `2cf577f89d231110f8772de6b52d4d8b`). We read its `create` function on the PDI. [PDI]

```javascript
const appACLPath = path.replaceAll("/", ".");
const companyCode = gs.getProperty("glide.appcreator.company.code");
let companyCodePrefix = "now";
if (!gs.getSession().getCurrentApplicationId().equals("global") && companyCode != "snc" && companyCode) {
    companyCodePrefix = "x." + companyCode;
}
const aclName = companyCodePrefix + "." + appACLPath + ".*";
```

So at create time:

1. The prefix is `now` when the selected application is Global.
2. The prefix is `now` when the company code is empty or is `snc`.
3. In every other case the prefix is `x.<company code>`.
4. Every `/` in the path becomes a dot.

`create` does not insert the ACL itself. It queues the event `sn_uibtk_api.create.experience.acl` (`sysevent_register` `bc5c1427a56f1110f877a4ad4cca489b`). The event carries the user's update set and `{aclName, roles}`. The script action "Create Experience ACLs" (`sysevent_script_action` `d9dc1827a56f1110f877a4ad4cca4803`) then calls `new Experience().createACL(aclName, roles, current.sys_scope)`. `createACL` inserts the `sys_security_acl` row when none exists, and one `sys_security_acl_role` row for each role (read-only case UIBT-136). [PDI] So the ACL appears a moment after the experience, and its author is `system`. The four `getVendorPrefix` steps of rule 2 are not used here. They describe only the rename rule. [PDI]

The company code is a property of the instance. The scope name of the app is not an input. On our PDI the property holds `906694`, which is also the vendor part of our scope names. [PDI] So our tests cannot tell the two inputs apart.

**Rule 2: rename time.** The business rule "Update Ux Route ACLs" on `sys_ux_app_route` runs after an update. [PDI] It splits the scope name at `_`:

1. Fewer than three parts gives `now`.
2. A first part other than `x` gives `now`.
3. A first part `x` gives `x.<second part>`.
4. But a second part `sn` or `snc` gives `now`.

The ACL name may also end in one route type in place of `*`, for example `now.sow.teams`. [PDI] The rename rule renames such an ACL after a route type changes. It looks for the exact name `<prefix>.<path>.<old route type>`. In the path it replaces only the first `/` with a dot. [PDI]

**The two rules can disagree.** Rule 1 reads the instance. Rule 2 reads the scope name. They differ when an app is made on one instance and its scope name carries another vendor code. They also differ for a path with two or more `/`. Six real ACLs in five apps have a vendor part that is not in the scope name: [GH]

| Scope name | Route ACL name |
|---|---|
| `x_snc_flt_mgmt` | `x.85636.flt-mgmt.*` |
| `x_759224_menu_bu_0` | `x.650939.menu-generating-operations-program-widget---sample-menu.*` |
| `x_895127_freelance` | `x.892799.freelance-platform.*` |
| `x_895127_freelance` | `x.892799.freelance.*` |
| `x_895127_freelance` | `x.892749.frworkspaces.freelance-platform-quotations.*` |
| `x_snc_911_operat_0` | `x.447499.911workspace.*` |

A seventh case has no `x_` scope at all: scope `sn_ciodashboard` has the ACL `x.hoo.cdio-test-dashboard.*`. [GH]

For `x_snc_` scopes both forms occur. 19 ACLs start with `now.`, for example `now.conference-notes.*` in scope `x_snc_bam_you_i_0`. [GH] 5 start with `x.snc.`, for example `x.snc.agent-scratchpad.*` in scope `x_snc_agentpad`. [SHARE] [GH] All 5 are from 2022. The script of rule 1 on our PDI gives `now` for the company code `snc`. So an older script without that check is the likely cause. [UNSURE]

**What a generator writes.** Take the prefix from the scope name by rule 2. Then the ACL name fits the URL and the rename rule. Turn every `/` in the path into a dot, as rule 1 does. Test UIBT-112 confirms the prefix for the scope `x_906694_tt10`: `x.906694`. [TEST] A wrong prefix does not close the page. It opens the page to every user with `canvas_user`. [TEST] No test shows which name the runtime reads when the two rules disagree, because on our PDI the company code and the vendor part of the scope are the same. [UNSURE] Add a test for it before you generate for a scope whose vendor code differs from the company code of the target instance.

Two prefixes are confirmed again by the test run of 2026-11-27. A named global app has the URL prefix `/now/` (test UIBT-03). An `x_` scope has `/x/906694/<path>/`, and `/now/<path>/home` gives "not found" there (test UIBT-80). [TEST]

Required route parameters follow as path parts: `/now/sow/record/<table>/<sysId>`. Optional parameters follow `/params/` as name and value pairs. The name is in kebab case: `/params/table/<t>/sys-id/<id>`. [SHARE]

**Who can open the page (test UIBT-09).** The test ran on 2026-11-28 with six users. [TEST] Section 15.4.9 has the full table. The rules for a generator are these.

- A page with NO route ACL of its own is not open to every logged-in user. Two `ux_route` ACLs with the name `*` decide. One asks for `canvas_user`. The other asks for `delegated_developer`, `sn_app_eng_studio.admin` or `sn_app_eng_studio.user`. A user with none of these roles gets "Access Denied".
- A specific ACL `now.<path>.*` wins over `*`. With the pair, the user needs a role of the pair. `canvas_user` alone is then not enough.
- No base role is needed for the shell. A user with only a custom role gets the Polaris header and the page.
- `admin` opens every page.
- A refusal is HTTP 200. The title is "Access Denied | (experience name) | ServiceNow". The content area shows "Security constraints prevent access to requested page". A page in the Portal App Shell shows a 403 line in its place (Chapter 15, section 15.4.9). The HTML still holds the sys_id of the page macroponent.
- A custom role can travel in the same update set. The `sys_update_xml.type` of a `sys_user_role` row is "Role".

That test used a Global experience. Tests UIBT-106 and UIBT-112 opened pages of every scope case with real logins of test users (batch N). [TEST]

**One access rule for every scope case (tests UIBT-106 and UIBT-112).** [TEST]

- The cases were: Global, a named app in the global scope, an `x_` scope by update set, an `x_` scope by Fluent, and a Fluent workspace.
- The rule is the same in all of them. The user needs a role of the experience's own route ACL. With no own route ACL, the `*` ACL decides, and the user needs `canvas_user`.
- The most specific ACL name decides alone: `now.<path>.<route>` beats `now.<path>.*`, and that beats `*`. The ACLs do not combine. A user with only the role of the wide ACL is refused on a route that has its own ACL.
- A page in an `x_` scope needs `x.<company code>.<path>.*`. A `now.<path>.*` ACL there is ignored at run time.
- A Fluent `Acl()` route ACL works at run time.

**"Roles: No roles found" explained (test UIBT-112).** [TEST] UI Builder 30.1.12 looks up `now.<path>.*` in every scope. So its Roles label is wrong for `x_` scope pages in both directions. It shows "No roles found" for the working ACL `x.<company code>.<path>.*`. It shows a role for a `now.<path>.*` ACL that the run time ignores. A generator must not use this label as a check. It must read `sys_security_acl` by name.

**The security rule: the route ACL protects the view, not the data.** [TEST]

- A refused page still runs its data resources. All calls answer HTTP 200.
- A refused user with `itil` saw "Access Denied" on the screen. The answer of `POST /api/now/uxf/databroker/exec/macroponent` still held the incident rows of the page's look-up data resource.
- So table ACLs, field ACLs and data broker ACLs must protect the data. A generator must never treat the route ACL as the guard of a table.

**The complete security rule (tests UIBT-200 and UIBT-207).** [TEST]

- The refusal is carried in the HTML document of `GET /now/<path>/<route>`. Its key `forwardedRoutes` maps the refused route to `custom403`. Every call is HTTP 200.
- The same document holds an early data request for the real page (`forOffDocumentEvaluation`). So the data resources run for a refused user.
- A user with no table access gets no rows.
- A refused user cannot run a transform data broker whose `execute` ACL needs a role that the user lacks. The answer is 403.
- The route ACL gives the data no protection of its own. A refused user who holds the data broker role ran the data broker.
- A data broker `execute` ACL with no role is open to logged-in users only. A guest gets 403.
- An experience made with an empty Roles field lets every logged-in user in, through a scripted `isLoggedIn()` ACL.
- A scripted route ACL follows the same name rule. Its role row and its script are joined with AND. A script with no `answer =` counts by the value of its last expression.
- `sys_ux_page_registry.auth_routes` works on the Portal App Shell only.
- `sys_ux_route_permission` is the share list for route records under "Dashboard viewport", not page access. An empty `read` row means nobody.
- The document of a public page names every other route of the experience in `forwardedRoutes`. A guest can read the route names.

Chapter 15, section 15.4.11, has the tables.

### 18.7.9 The direction of `order`

Many UX tables have a field named `order`. The word does not mean the same thing on every table. On some tables the lowest value wins. On others the highest value wins. A generator that uses one rule for all of them writes wrong rows. This table puts the rules side by side. Chapter 11, section 11.13.5, holds the same rules for the theme tables.

| Table.field | What `order` decides | Direction | Evidence |
|---|---|---|---|
| `sys_ux_screen.order` | Which variant of a page a user gets | The audience filter comes first. A variant whose condition matches ranks above a variant with no condition (test UIBT-206). Inside each of these two groups the lowest value wins. In a tie the LOWER `sys_ux_screen.sys_id` wins (test UIBT-109). | [TEST] for conditions and order (section 18.2.1); [VID VEwmfs3HHwI 42:50] [VID 5ZcP2cQ7uQw 3:14]; [TEST] for an audience on the variant with the lower order (test UIBT-07) |
| `sys_ux_applicability_m2m_screen.order` | The priority of an audience on a variant, by the documents | The documents say that a lower value has a higher priority. In test UIBT-115 the field played no part in the variant choice: the values 5 and 10, swapped, gave the same result. | [DOC] [TEST] UIBT-115 |
| `m2m_app_theme.order` | Which theme of a shell is the default, and the order of the tiles in Preferences > Theme | **The lowest value is the default.** On dev435256 the stock rows of the Unified Navigation shell are Coral at 0 and Polaris at 1. A custom row at -1 became the default for the whole shell (test UIBT-61). A user preference beats `order`, but only for a published theme. | [DOC] [PDI] [TEST] UIBT-61 |
| `m2m_theme_style.order` | Which style wins for the same style value in one theme | **The highest value wins.** Base styles have `order` = `0`. An override style gets a higher value, such as `100`. Test B1-19 proved it with a swap of two orders. The styles merge hook by hook. A negative value works. | [DOC] [PDI] [TEST] B1-19 |
| `m2m_app_config_theme.order` | Which theme row of one experience gives the theme | **The lowest value wins.** The other rows are not used, and the themes do not merge (follow-up of test UIBT-63). At a tie the older row won, in one sample. The instance reads these rows only when `sys_ux_page_registry.parent_app` is empty (section 18.6.7). No row had an audience. | [TEST] UIBT-63 |
| `sys_ux_keyboard_shortcut.order` | Which shortcut wins when two collide | The highest value wins. | [PDI] |
| `sys_declarative_action_assignment.order` | Which action wins among rows with the same `specificity` | A lower value has priority. The field hint says so. | [PDI] |
| `sys_declarative_action_assignment.specificity` | Which action row fits a table best | Not an order field, but it ranks first. The business rule of section 18.6.6 computes it. Chapter 10 gives how the platform uses it. | [PDI] |
| `sys_ux_registry_m2m_category.order` | The place of an experience in the Workspaces menu | The lowest value shows first, when sorting is on. | [DOC] |
| `chrome_toolbar` item `order` | The place of an item in the side navigation | Real values rise down the list: `100` for Home, `200` for List. | [SDK] [GH] |
| `sys_ux_page_property.order` | **Nothing that we found.** It breaks no tie between two rows of one `name` on one experience. UI Builder wrote `1000` on both rows of set A. | No direction. The row with the higher sys_id won in 9 of 9 cases, whatever its `order`, scope or creation time. | [TEST] UIBT-103 |
| `sys_ux_app_route.order` | It breaks no tie between two routes of one `route_type` on one app configuration. The help text names tab lists as its use; that use is not tested. [UNSURE] UI Builder wrote `0`. | No direction for a tie. The route with the higher sys_id won in 4 of 4 cases, whatever its `order`. | [TEST] UIBT-103 |

**`order` breaks no tie on two tables (test UIBT-103).** This is the main finding of that test. [TEST] Among two `sys_ux_page_property` rows of one name, the row with the higher sys_id wins. Among two `sys_ux_app_route` rows of one `route_type`, the row with the higher sys_id wins. The first round of the test looked like "the highest `order` wins". But the winner also had the higher sys_id each time, by chance. Two more rounds with chosen sys_ids told the causes apart. The same pattern showed in test UIBT-104: of two experiences on one path, the row with the higher sys_id took the URL. The likely cause is a read in sys_id order, where the last row replaces the earlier one. The tests do not show the cause. [UNSURE]

These rules follow for a generator.

1. **For variants, a matching condition comes first, then low `order`.** Give the fallback variant no condition. Its `order` then does not matter against variants with a condition. [TEST] Give the most specific variant the lowest `order`. Give each variant of one screen collection its own value. Do not rely on the rule for equal orders. Giving the fallback the highest `order` is the tested choice for audiences. In test UIBT-07 the audience variant had `order` = `-10` and the fallback had `0`. A user with the role got the audience variant. A user outside the audience fell through to the fallback. `admin` got the audience variant without the role. [TEST] The audience row had `role_names` only, and the instance filled `api_name`. [TEST] Test UIBT-109 tested two variants with the same order and different audiences: a user in both gets the lower `sys_ux_screen.sys_id`. An audience variant with a higher `order` than the fallback never shows. [TEST]
2. **For theme styles, high means wins.** Link the stock styles at `order` = `0`. Link your own override style at a higher value. [TEST]
3. **For the two tables that apply a theme, low means wins.** These are `m2m_app_theme.order` and `m2m_app_config_theme.order`. Never give two rows the same value. [TEST]
4. **For page properties and routes, `order` does not help.** Never write two `sys_ux_page_property` rows with one name on one experience. Never write two `sys_ux_app_route` rows with one `route_type` on one app configuration. Never write a `sys_ux_page_registry.path` that exists. If a clash exists, the row with the higher sys_id is live. [TEST]

One case does not fit the variant rule alone. Two data sets on the PDI have a variant with no condition at a lower order than variants with a condition. [PDI] So a condition may rank above `order`. Test B1-12 settled this on the PDI. [TEST]

| Case | Result |
|---|---|
| No conditions, orders 0 and 10 | The screen with order 0 was shown. The same held after we swapped the orders. |
| Fallback at order 0, conditioned screen at order 100, condition matches | The conditioned screen was shown. |
| The same pair, condition does not match | The fallback was shown. |
| Two screens with the same matching condition, orders 0 and 10 | The screen with order 0 was shown. The same held after we swapped the orders. |
| Two screens with a condition, no fallback, no condition matches | The page title was "Not found". |
| No conditions, both at order 0 | The screen with the lower `sys_ux_screen.sys_id` was shown, in two samples. |

The last row rested on two samples. Test UIBT-109 proved the tie rule: the lower `sys_ux_screen.sys_id` won in 5 of 5 routes and for every user. [TEST] Those first tests used no audiences, no inactive screens and no deleted default variant. Tests UIBT-109 and UIBT-115 covered them. [TEST]

**The complete variant rule (tests UIBT-109, UIBT-115 and UIBT-206).** [TEST] The tests used real logins of four test users. One rule fits all 60 results of test UIBT-109. Test UIBT-206 added step 3 and tested the five steps together, in 10 routes that mix conditions, audiences and ties.

1. Drop inactive screens.
2. Drop screens whose audience the user is not in. A screen with no audience row fits everyone. If none is left, the user gets "Access Denied".
3. Screens whose `sys_ux_screen.screen_condition` fits the route parameters come first. Drop screens whose condition does not fit. Screens with no condition come after all fitting ones. If only non-fitting screens are left, the user gets "Page not found".
4. Inside the group, take the lowest `sys_ux_screen.order`.
5. In a tie, take the lowest `sys_ux_screen.sys_id`.

- Note the contrast. For page properties and routes the HIGHER sys_id wins (test UIBT-103). For screens the LOWER sys_id wins.
- An audience gives no priority. The name, the creation order and the macroponent sys_id do not matter.
- No fitting variant gives "Access Denied". No active screen gives "Page not found".
- Scripted `sys_ux_screen_condition` rows on a top-level variant do nothing. The Table API refuses them through the business rule "Disallow scripted conditions for screens". An update set commit lets them in, and the run time ignores them.
- Test UIBT-109 did not mix in `sys_ux_screen.screen_condition`. Test UIBT-206 did. [TEST] A fitting condition ranks above `order`, and above an audience variant with a lower order. The audience step still comes first. The server does it: the HTML document of the page lists only the screens that are left for this user.
- Scripted `sys_ux_screen_condition` rows inside a viewport are accepted by the Table API. They changed nothing when the nested page was opened by URL (test UIBT-206). [TEST] A viewport loaded by a handler or by tabs was not tested. [UNSURE]

The audience fields (test UIBT-115): `roles` alone works. `role_names` wins when both are filled. Names match without regard to case. One of several audiences is enough. `sys_ux_applicability.active` = false still filters. An inactive link row, or an audience with no role, fits everyone. [TEST] Chapter 15, section 15.6.8, has the tables.

Two later tests confirm the condition rule with rows written through the Table API. In test UIBT-06 a variant with a matching condition was shown. In test UIBT-64 a `table=problem` variant beat the variant with no condition at the same `order`. [TEST]

## 18.8 Business rules that fill fields

UI Builder and the forms save rows one by one. Business rules then fill fields, check values and create child rows. A generator skips that step. So it must know what the rules would have done.

We listed every business rule on the UX tables of the PDI. A query on `sys_script` for this check returned 135 rules on the `sys_ux_*`, `sys_uib_*` and `sys_declarative_*` tables. Of these, 133 are active. [PDI] On 2026-11-28 the same query returned 137 rules. Read-only case UIBT-136 read the scripts of 57 of them, and the script includes behind them. [PDI] Section 18.8.2 lists what the 57 rules show. A read of a script shows what the code says. It does not prove that the code ran. The tables below hold the ones that matter to a generator.

What is proven about when they run:

- An interactive save runs them. The rows that UI Builder wrote have `unique_name` filled. [TEST]
- A Fluent install did not run "Calculate Data Broker API Name" or "UxPage Property Unique Name". [TEST]
- An update set commit did not run the same two rules. `api_name` and `unique_name` were still empty after the commit. [TEST]
- A commit showed no message for a page row with broken JSON in `composition`. [TEST]
- Test UIBT-104 tested more for a commit. [TEST] A commit does not run "Enforce unique URL path". It does not run "Update Ux Route ACLs". It does not fill `required_translations`. It applies no dictionary default. So four of four rules tested do not act.
- One field looked like an exception: a read after a commit shows `sys_ux_applicability.api_name`. It is not filled. The field is a calculated field, and the stored column is empty (test UIBT-226). [TEST]
- The other rules were not tested for a commit. [UNSURE] Assume that a commit runs none of them. That assumption held in every test. It is safe: a field that the generator wrote is right in both cases.
- A Table API insert or update runs them. Section 18.8.1 lists what the platform did on that path. [TEST]
- A Fluent install ran no business rule in test UIBT-80. `required_translations` stayed as written. [TEST]
- Test UIBT-226 tested more for a Fluent install. [TEST] No rule that we tested ran in five installs. Section 18.8.1 lists the rules. The install does apply dictionary defaults, and that is the difference from a commit.

**Rules that compute a field.** Write the value yourself.

| Table | Business rule | Runs | What it sets |
|---|---|---|---|
| `sys_ux_data_broker` | Calculate Data Broker API Name | before insert, update; when `name` changes | `api_name` = `<sys_scope.scope>.<name>`; scope `global` when the scope is empty |
| `sys_ux_page_property` | UxPage Property Unique Name | before insert, update | `unique_name` (section 18.7.5). For `type` = `choicelist` it copies `choices` into `value`. For other types it clears `choices`. |
| `sys_declarative_action_assignment` | Set Specificity for records - DA | before insert, update | `specificity` (section 18.6.6) |
| `sys_ux_form_action` | Set specificity for ux actions | before insert, update; when `table` changes | `specificity` = 10 times the number of tables in the hierarchy of `table`, or 0 for `global` |
| `sys_ux_form_action_layout` | Set Speficity (spelled so on the instance) | before insert, update | `specificity` = 10 times the number of tables in the hierarchy of `table` (0 for `global`), plus 10 when `action_config` has a value |
| `sys_ux_m2m_action_layout_item` | Copy layout items values to m2m record | before insert | `variant` from the layout item's `color` (`secondary` with no layout item), `order`, `icon`, and `display_type`: `1` when the layout item has `overflow`, else `0` |
| `sys_ux_m2m_action_layout_item` | Update action layout m2m table field | before insert, update | `table` = the table of the `ux_form_action_layout` row, or `global` when that field is empty |
| `sys_ux_page_registry` | Enforce default parent app on creation | before insert; when `root_macroponent` has a value | `parent_app` = `c4b650c2c702201072b211d4d8c260a4` (UXR Base Unified App) when the field is empty and the shell is, or extends, the UXR Base Experience Shell. On a Table API insert the field was filled for both portal shells too (test UIBT-13). [TEST] It was also filled for the Workspace App Shell (test UIBT-63). [TEST] The rule runs on insert only. A later PATCH to an empty value stays empty (test UIBT-63). [TEST] It also replaces the shell `fee17a0f5b130010b913cbd59b81c7c2` (UXR Blank AppShell) with the UXR Base Experience Shell. |
| `sys_ux_macroponent` | Extract translations from UX Macroponent | before insert, update | `required_translations`, built from `composition`, `data` and `internal_event_mappings` (section 18.6.3) |
| `sys_ux_screen` | Extract translations from UX Screen | before insert, update; no condition | `required_translations` = `UxFrameworkScriptables.extractTranslations(macroponent_config)` (script read in UIBT-136) |
| `sys_ux_page_property` | Extract Translations from Page Property | before insert, update; when `type` is `json` or `name` is `experienceTitleAlias` | `required_translations` from `value`. For `experienceTitleAlias` the plain value is first wrapped as a `TRANSLATION_LITERAL`. |
| `sys_ux_client_script` | Extract translations - UX Client Script | before insert, update, order 3000; when `script` or `type` changes | `required_translations` = JSON with indent 4 of every `helpers.translate(…)` and `helpers.translateSync(…)` call in the script (script include `CreateUXTranslations`) |
| `sys_ux_client_script_include` | Extract translations - UX Script Include | before insert, update, order 3000; when `script` changes | The same call, with `script` only |
| `sys_declarative_action_payload_mapping` | Extract Translations | before insert, update; when `payload_map` changes | `required_translations` from the `translate("…")` term values of `payload_map`; an empty string when there is none |
| `sys_declarative_action_assignment` | Extract Translations From Input Map; Extract Translations From Payload Map | before insert, update | `required_translations` from `translate("…")` calls. The first runs for the type `interaction` when `interaction_input_map` changes. The second runs for `uxf_client_action` when `payload_map` changes. |
| `sys_declarative_action_assignment` | Set action attributes | before insert, update; type `action_component`, when `ui_component` changes | `action_attributes`, a JSON object built from the attributes of `ui_component`; `{}` when `ui_component` is empty. The rule rejects nothing. |
| `sys_declarative_action_assignment` | onInsert - Set condition fields defaults | before insert | `read_access` = `true` and `required_user_role_names` = `snc_internal`, each when it is null. The rule rejects nothing. |
| `sys_ux_macroponent` | Empty persistence config field | before insert, update; when `category` is not `component`, `page` or `controller` | Clears `state_persistence_config`. The script is empty; the rule uses "Set field values". The rule rejects nothing. |
| `sys_ux_macroponent`, `sys_ux_screen`, `sys_ux_addon_event_mapping`, `sys_ux_controller`, `sys_ux_extension_point`, `sys_uib_toolbox_component` and five more tables | "Fomrat JSON on record update" (spelled so on the instance) | before insert, update | The text form of the JSON fields. The script is one call: `new JsonFormatterForMetadataRecords().formatJsonRecord(current)`. Read-only case UIBT-136 read that script include (`e573310577022110569156391e5a9904`). It loops over every field of the record. For a field of dictionary type `json` it stores `JSON.stringify(JSON.parse(value), sortKeys, 4)`. Object keys are sorted; arrays keep their order. The include has no `try`/`catch` and no check for an empty value. The five more tables are `sys_ux_app`, `sys_ux_interface`, `sys_ux_component_preset`, `sys_ux_controller_preset` and `sys_ux_dynamic_route_mapping`. The effect is tested: a Table API insert or update stores every JSON field of the row again with sorted keys and an indent of four spaces. This includes fields that a PATCH did not send (tests UIBT-05, UIBT-34, UIBT-83). [TEST] |

All rows: [PDI].

The JSON text form is free in practice. Real files hold pretty-printed JSON with `" : "` separators, JSON with four-space indents, and minified JSON. All of them come from working instances. [SHARE]

**Rules that create other rows.** Write those rows yourself.

| Table | Business rule | Runs | Rows it creates |
|---|---|---|---|
| `sys_declarative_action_payload_definition` | Generate / Update Variables | after insert, update; when `payload_template` changes | one `sys_declarative_action_payload_field` per leaf key |
| `sys_declarative_action_payload_definition` | Generate / Update Map Records | after insert, update; when `applicable_to` or `payload_template` changes | one `sys_declarative_action_payload_mapping` per model |
| `sys_declarative_action_assignment` | Setup UX Form Action Info | after insert, update; model "Form" and `form_position` = `action_bar` | `sys_ux_form_action` and `sys_ux_form_action_layout_item`, when they do not exist |
| `sys_ui_action` | Format for Configurable Workspace | after insert, update; when `format_for_configurable_workspace` is true | the same two rows for a UI action |
| `sys_ux_form_action_layout` | Auto Create Layout Items | before insert | default layout items for the table. It also sets `use_layout_items_only` to `true`. |
| `sys_ux_app_route` | Update Ux Route ACLs | after update | renames `ux_route` ACLs that end in the old route type |
| `sys_ux_screen` | Sync Screen name to Macroponent | async, insert and update; when `name` changes | updates `sys_ux_macroponent.name` when one screen uses the page. Test UIBT-64 saw it: a copied page was renamed to the name of its new screen. [TEST] |

All rows: [PDI].

A speaker saw the same effect in the forms. A new action layout for Incident got 11 default items. [VID vAF0j2it14U 7:55]

**Rules that reject a row.** Check the same things before you write.

| Table | Business rule | What it rejects |
|---|---|---|
| `sys_ux_page_registry` | Abort If UX App Path Invalid | a path with wrong characters or a reserved route |
| `sys_ux_page_registry` | Enforce unique URL path | a path that equals another path, or that equals another path with its last part removed, or the other way round |
| `sys_ux_page_registry` | Check base url path depth | a path with more than 2 parts. Tested: 3 parts give HTTP 403 (test UIBT-138). [TEST] |
| `sys_ux_page_registry` | Disallow >1 page registries per UX App | a second registry for one app config. Tested: HTTP 403 on a Table API insert (test UIBT-138). [TEST] |
| `sys_ux_page_registry` | Prevent app shell ui update | a change of `root_macroponent` when `admin_panel_table` is `sys_ux_app_config`. A Table API PATCH got HTTP 403 (test UIBT-63). [TEST] |
| `sys_ux_page_registry` | Check for primary experience | a change of `parent_app` while a `sys_ux_app` row names this registry in `primary_experience` |
| `sys_ux_page_property` | Validate value if type is JSON | a `value` that is not valid JSON when `type` is `json` |
| `sys_ux_screen` | Validate screen conditions | a duplicate screen, a screen that is its own parent, a condition with a wrong form |
| `sys_ux_screen` | Detect Circular Dependency | a screen whose `parent_macroponent` is the page of another screen in the same screen collection |
| `sys_ux_macroponent` | Macroponent validator | Nothing. It never stops the save. We tested four faults. It reported only one: a missing form factor. See below. [TEST] |
| `sys_ux_macroponent` | Keyboard Shortcut Validator | entries that are not valid page-level keyboard shortcuts. The rule runs before insert and update, at order 200. Its message is "Some entries are not valid page-level keyboard shortcuts. Please review and update them." |
| `sys_ux_macroponent` | Detect Extends Circular Dependency | a row whose `extends` is the row itself; a row that a row in its `extends` chain extends; a chain that reaches depth 10 |
| `sys_ux_macroponent` | Detect Controller Circular Dependency | only `category` = `ui_controller` with a value in `ext_controller_dep`: a cycle over `ext_controller_dep[].controllerSysId`, or more than 20 levels |
| `sys_ux_macroponent` | Restrict controller data id | only `category` `controller` or `ui_controller`: a `data` entry with `elementId` = `controller` |
| `sys_ux_macroponent` | Restrict controller properties | only `category` `controller` or `ui_controller`: a key that is in both `props[].name` and `output_prop_mapping`, or a key named `inputs` |
| `sys_ux_macroponent` | Block deprecated UXR Blank Appshell | a change of `extends` to `fee17a0f5b130010b913cbd59b81c7c2`. The message starts "UXR Blank AppShell is deprecated". |
| `sys_ux_macroponent` | Empty persistence config field | Nothing. An earlier text listed it here by its name. It only clears a field; see "Rules that compute a field". |
| `sys_ux_page_property` | UXR session ping validator | only `name` = `uxr_session_ping`: a row whose `type` is not `integer`, or whose `value` is not 0 and not 30 to 1800 |
| `sys_ux_controller` | Prevent save if Definition already used | a changed `controller_macroponent` that another `sys_ux_controller` row already uses. Order 50. |
| `sys_ux_extension_point` | Force controller to be provided | a row with `controller` and `controller_dependencies` both empty |
| `sys_ux_extension_point` | Restrict controller dependency dep key | an entry of `controller_dependencies` with `depKey` = `controller` |
| `sys_ux_extension_point` | Verify Component Field | a `type` other than `viewport` with an empty `component`, or the `type` `viewport` with a `component` |
| `sys_ux_data_broker` | Abort insert of duplicate properties | two `props` entries with one `name` |
| `sys_ux_data_broker` | Databroker Definition Validator | `props` or `output_schema` that is not valid JSON |
| `sys_ux_event` | Enforce Uniqueness on Event Name | a second event with the same `event_name` in one scope |
| `sys_ux_event` | Validate and Format JSON on update | JSON that the formatter cannot parse. The message names the field "Properties". The same rule formats the JSON. |
| `sys_declarative_action_payload_definition` | Verify Payload | a `payload_template` that is not valid JSON |
| `sys_ux_form_action_layout_item`, `sys_ux_m2m_action_layout_item` | Abort duplicate actions on layout | the same action twice on one layout. A grouped item with no action passes. |
| `sys_ux_app_route` | Check Duplicate Extension Point | only when `extension_point` is not empty: a second route with the same `route_type` and the same `extension_point`. The message is "Route - <route_type> already exists for this Extension point". |
| `sys_declarative_action_assignment` | Validate and Format Input Map JSON | only the type `interaction`: an `interaction_input_map` that is not JSON; an `interaction` that names no `sys_ui_interaction` row; a row whose `inputs` is not JSON; a required input with no value in the map. The rule also formats the JSON fields of the row. |
| `sys_declarative_action_assignment` | Set action attributes; onInsert - Set condition fields defaults | Nothing. An earlier text listed both here. They only set fields; see "Rules that compute a field". |

All rows: [PDI]. Read-only case UIBT-136 read the scripts of the rows that said "Scripts not read".

We read the rule "Macroponent validator" for this check. [PDI] The table gives its settings.

| Setting | Value |
|---|---|
| `sys_script` sys_id | `344e0850233200100e4bc50947bf65cd` |
| Table | `sys_ux_macroponent` |
| Application | Global |
| When | before insert and update |
| Order | 100 |
| Advanced | yes |
| Condition | none |

All rows: [PDI].

The main part of its script is short:

```js
var results = UxFrameworkScriptables.validateMacroponent(current);
if (results.length !== 0) {
	gs.addErrorMessage(gs.getMessage('Validation results: {0}', results.join('; ')));
	gs.addInfoMessage(gs.getMessage('Record was saved.'));
}
```

Four facts follow. All are [PDI].

- The checks are inside the platform call `UxFrameworkScriptables.validateMacroponent`. `UxFrameworkScriptables` has no `sys_script_include` row. So nobody can read its checks on the instance.
- The rule does not abort. It never stops the save.
- When the result is not empty, the rule adds two messages. The error is `Validation results: ...`, with the results joined by "; ". The info message is `Record was saved.`
- One step comes first for some rows. The row must have a value in `sys_ux_macroponent.ext_controller_dep`, and `UxFrameworkScriptables.isCBComponent(current.sys_id)` must be true. Then the rule calls `new JsonValidatorForExtControllerDepField().validateJsonRecord(current)`.

A second rule on the same table can stop a save. Its name is "Keyboard Shortcut Validator". It runs before insert and update, at order 200. It aborts with this message: "Some entries are not valid page-level keyboard shortcuts. Please review and update them." [PDI]

So a form save of a generated page row is a cheap test. But the test is weak, as test UIBT-00f shows below. An update set commit does not show these messages. A page row with cut-off `composition` text gave no message at preview or commit. [TEST]

Test UIBT-00f made the form save on dev435256. [TEST] A first run put three faults in `composition` at once. The row saved with no message. A fourth fault in the layout model gave a message. The figure below is from that run. In that run, the shape of the client script reference was a guess.

A second run repeated the test with the real shape. [TEST] The row was "UIBM faulty macroponent 2" (`sys_ux_macroponent` sys_id `0c62898283349310d6401665eeaad3de`). We saved it through the classic form with one fault for each save. A real page stores a client script reference in `eventMappings[].targets[]` in this shape:

```json
{"type":"CLIENT_SCRIPT","targetId":…,"clientScript":{"payload":{"type":"JSON_LITERAL","value":{}},"sysId":"<sys_ux_client_script sys_id>"},"broker":null,…}
```

| Save | Fault | Message |
|---|---|---|
| Baseline | none | none |
| i | a node with no `definition` | none |
| ii | a `CLIENT_SCRIPT` target with a `sysId` that no row has | none |
| iii | a duplicate `elementId` | none |
| iv | `layout.queries[].queryId` = `uibm_missing_ff`, which names no form factor | red: "Validation results: Form factor definition is missing for uibm_missing_ff. Try using an existing form factor or create a new one"; blue: "Record was saved." |

All rows: [TEST].

So the client script fault is now a fair test. The validator does not check that reference. [TEST]

The validator reported one of the four faults: the missing form factor. It stopped no save. [TEST] So a form save with no message does not prove that `composition` is correct. The full list of checks is still unknown. [UNSURE]

![The `sys_ux_macroponent` form of "UIBM faulty macroponent" after a form save in the first run. The red message names a missing form factor definition. The three faults in `composition` gave no message.](../images/req-ch18-03.jpg)

There are also delete rules. They matter for test clean-up. All are [PDI].

| Table | Business rule | What a delete also removes |
|---|---|---|
| `sys_ux_page_registry` | Cascade deletion of sys_ux_app_config | the row in `admin_panel`, when `admin_panel_table` is `sys_ux_app_config` |
| `sys_ux_page_registry` | Cascade Delete - UX Page Metadata | the `sys_ux_list_menu_config` row named in the page property `listConfigId`, with its `sys_ux_list` and `sys_ux_list_category` rows; the `sys_ux_applicability` row named in `wbApplicabilityConfigId`, with its `sys_ux_applicability_m2m_list` rows |
| `sys_ux_screen` | Delete Macroponent | the page macroponent, when its `category` is `page`, it is not of the type `shared-page`, and no other screen uses it |
| `sys_ux_app_config` | Cascade deletion of sys_ux_page_registry | the first `sys_ux_page_registry` row with `admin_panel` = this sys_id and `admin_panel_table` = `sys_ux_app_config` (script read in UIBT-136). With the registry rule above, the delete works from both sides. |
| `sys_ux_app_route` | cascade delete of dependent routes | all `sys_ux_dependent_route` rows with `dependent_route` = this sys_id (script read in UIBT-136). The same script is on `sys_ux_interoperable_route`. |

The second row is a risk for tests. By the script, a delete of the registry row also deletes the list menu configuration that `listConfigId` names. The script does not check whether another experience uses that configuration. The default value of `Workspace()` is the stock configuration `d305c0a873601010a0a79329faf6a7cb`. [SDK] Check `listConfigId` before you delete a test experience.

### 18.8.1 Three write paths: what the platform does on each

A transpiler can write rows in three ways. The platform does different work on each path. The test run of 2026-11-27 proved the rows below. [TEST] The update set column also rests on the import tests of section 18.2.1 and on tests UIBT-104 and UIBT-105 of 2026-11-28. [TEST] Test UIBT-226 of 2026-11-28 filled the Fluent column. It installed the Fluent app "UIBM T226 Fluent 3" (`x_906694_uibm_th`) five times with now-sdk 4.14.3 and read every row back. [TEST] No browser ran in that test. So each cell part that needs a browser keeps the tag [UNSURE].

| What | Update set commit | Table API insert | Fluent install |
|---|---|---|---|
| Business rules of this section | Do not run, for every rule tested (tests B1-05, UIBT-104, UIBT-107, UIBT-114 and UIBT-119) | Run | Do not run, for every rule tested (tests UIBT-80 and UIBT-226). The list is under the table. |
| Dictionary defaults | **Not applied** (test UIBT-104). A boolean with no element reads `false`. Text, integer and JSON fields stay empty. Write every field. | The platform applied its defaults to the fields that we did not send (section 18.6.3) | **Applied by the install** (test UIBT-226). The build writes no element for a field that the source leaves out. The SDK sentence `Record()` "does not populate fields with their platform default values" describes only that build output. [SDK] Every built element has `apply_defaults="true"`, and the instance fills the default. Examples: `sys_ux_page_registry.active` = `true`, where a commit gives `false`. `sys_security_acl.active` and `admin_overrides` = `true`. `sys_ux_app_route.order` = `0` and `sys_ux_page_property.order` = `1000`. `sys_ux_client_script_include.access` = `package_private`. `{}` in `sys_ux_macroponent.keyboard_shortcuts`, `form_factors` and `style_config`. Fields that a business rule fills stay empty. [TEST] |
| "Enforce unique URL path" on `sys_ux_page_registry` | **Does not run** (test UIBT-104). Two experiences can then share one `path`. The row with the higher sys_id took the URL. | Not tested [UNSURE] | **Does not run** (test UIBT-226). Two rows with one `path` were stored in one install, with no message. [TEST] Which row takes the URL needs a browser. [UNSURE] |
| "Update Ux Route ACLs" on a change of `sys_ux_app_route.route_type` | **Does not run** (test UIBT-104). The ACL keeps the old name. Write the renamed ACL row. | Runs on a `PATCH`, with no elevated role (test UIBT-104) | **Does not run** (test UIBT-226). The ACL keeps the old name. Change the name in the `Acl()` call. [TEST] |
| `sys_ux_macroponent.required_translations` and `sys_ux_page_property.required_translations` | **Not filled** (test UIBT-104). The field stays as written, or empty when the element is left out. Write the full list. | Built again from the JSON, with `"code": ""` (tests UIBT-40 and UIBT-10). The before rules "Extract translations from UX Macroponent" and "Extract translations from UX Screen" do this on every insert and update. They add a missing message and remove an entry that no node uses (test UIBT-119). | Stays as written, or empty. Write the full list (tests UIBT-80 and UIBT-226). |
| `sys_ux_data_broker.api_name`, `sys_ux_page_property.unique_name` | Stay empty. Write them (tests B1-05 and UIBT-116). | Both are filled (tests UIBT-50 and UIBT-116). In a named global application `unique_name` starts with `global.` | Stay empty unless the source writes them (tests UIBT-81, UIBT-82 and UIBT-226) |
| `sys_ux_applicability.api_name` | **Shown, not stored** (tests UIBT-104, UIBT-116 and UIBT-226). A read shows `global.UIBM T104A Audience`. The field is a calculated field (`sys_dictionary.virtual` = `true`). The stored column is empty: the query `api_name=global.UIBM T116 Aud` finds no row. [TEST] | Stored (test UIBT-51). The query by `api_name` finds the Table API row "UIBM T116 AutoAud" (test UIBT-226). | **Shown, not stored** (test UIBT-226). A read shows `<scope>.<name>`. The query `api_name=<value>` does not find the row; `api_nameISEMPTY` does. [TEST] Whether a page finds an audience by a computed name needs a browser. [UNSURE] |
| `sys_ux_client_script_include.api_name` | **Shown, not stored** (tests UIBT-116 and UIBT-226). A read shows `global.UIBM T116 IncAuto`. The query `api_name=global.UIBM T116 IncAuto` finds no row. The calculation returns a written value first, else `<scope>.<name>`. [TEST] | Stored (test UIBT-116). Only a Table API insert stores a value that nobody wrote (test UIBT-226). | **Shown, not stored**, as for the audience (test UIBT-226). Write `api_name` in the source; a written value is stored. [TEST] Whether a script can call an include by a computed name needs a browser. [UNSURE] |
| A second row with an `api_name` that exists, on `sys_ux_data_broker*` or `sys_ux_client_script_include` | **The commit DROPS the row.** The preview shows 0 problems, and the set says "committed". The error is only in `sys_update_set_log` (test UIBT-116). | HTTP 403, "Error during insert of ..." (tests UIBT-108 and UIBT-116) | **The install DROPS the row** and says "Installation completed" (test UIBT-226). All other rows of the install are written. The only trace is in `syslog`, level error, source `com.glide.ui.ServletErrorListener`: "Duplicate entry ... for key 'api_name'" (for an include: `api_name_2`). For an include this happens only when both rows have a stored `api_name`. A row whose name is only computed does not block a second row. Then two or three rows show one `api_name`. [TEST] |
| A second `sys_ux_applicability` row with an `api_name` that exists | Written. Two rows show one `api_name` (test UIBT-116). The dictionary says `unique` = `true` for the field. Both stored columns are empty, so the index sees no clash (test UIBT-226). Two stored values on this path were not tested. [UNSURE] | HTTP 403 (test UIBT-116) | Written. Two rows show one `api_name`, with no error (test UIBT-226). The stored columns are empty on both. |
| `sys_security_acl.decision_type` with no element in the payload, or with an empty element | Empty right after the commit. `allow` about 10 seconds later. The script action "Update ACL default decision_type" writes it (event `loader.tables.processed`; test UIBT-F2). [TEST] | Not compared | `allow` at the first read, about one minute after the install (test UIBT-226). [TEST] The cause is not split: the install default or the script action. [UNSURE] `Acl()` always writes the element. The type check refuses `decision_type: ''` (TS2322). |
| `sys_security_acl.active`, `admin_overrides`, `advanced`, `local_or_existing` with no element in the payload | No default: `active` and `admin_overrides` stay `false`, `local_or_existing` stays empty (test UIBT-F2). [TEST] | Not compared | **Defaults applied**: `true`, `true`, `false`, `Existing` (test UIBT-226). This differs from a commit. A `Record()` on `sys_security_acl` installs with no elevated role. [TEST] |
| `sys_app.license_model` with no element in the payload | **Got a value**: `none` (Share imports of 2026-11-28). Not looked into. The dictionary default `none` is on `sys_package.license_model`. [UNSURE] | Not compared | The case does not exist on this path. The build always writes `none` into the `sys_app` file (test UIBT-226). [TEST] |
| `sys_created_on`, `sys_updated_on`, `sys_name` with no element in the payload | The commit time is stored in both dates. `sys_name` is computed (test UIBT-105, Share Drawer file). | Set by the platform | Set by the platform. `sys_name` is computed. A later install that changes the row leaves `sys_updated_on` and `sys_mod_count` as they are (test UIBT-226). [TEST] |
| A number field with the text `NaN` | Stored empty, with no message (Share Drawer file) | Not tested [UNSURE] | The type check refuses it (TS2322). When forced, the file holds `<order>NaN</order>`, and the field is stored empty with no message (test UIBT-226). [TEST] |
| `sys_policy` in the body | **Never write it.** A commit stores `<sys_policy>read</sys_policy>`. The row is then read-only: a Table API write gets HTTP 403 "ACL Exception Update Failed due to security constraints" (test UIBW-03). [TEST] A second commit with an empty `<sys_policy/>` does not remove `read`. UI Builder shows no read-only banner on such a custom page (test UIBT-201). [TEST] | **Never send it.** A POST stores an empty row. A PATCH returns 200 and changes nothing (test UIBT-143). | **Do not write it.** The install stores `read` as written. The next install still updates the row, so the value does not protect the row from its own app (test UIBT-226). [TEST] The read-only mark on a form and in UI Builder needs a browser. [UNSURE] |
| `sys_metadata_link.payload` | A commit of a link row with a payload creates the wrapped data row (test UIBT-131) | Left empty. The platform builds no snapshot on a plain insert (test UIBT-131). | An install of a link row with a payload creates the wrapped data row, as a commit does (test UIBT-226). [TEST] |
| "Disallow >1 page registries per UX App" and "Check base url path depth" | **Do not run** (test UIBT-201). A second registry for one app config is stored, and both paths open the same app config, each with its own title. A path of 3 parts is stored, and the experience gives "Page not found". [TEST] | Run: HTTP 403 (test UIBT-138) | **Do not run** (test UIBT-226). A second registry for one app config was stored. A path of 4 parts was stored. [TEST] Which experience the URL opens needs a browser. [UNSURE] |
| `order`, `variant` and `table` of a new `sys_ux_m2m_action_layout_item` row | Stay as written (test UIBT-114 wrote the row) | **Overwritten** with the values of the layout item and the layout (tests B1-18 and UIBT-126) | Stay as written (test UIBT-226). `display_type` stays empty. [TEST] |
| `use_layout_items_only` of a new `sys_ux_form_action_layout` | Stays as written: `false` stays `false` (test PV110-T8). [TEST] | Stored as `true`, whatever is sent. The platform adds link rows for stock items: 5 for `task`, 8 for `incident` (tests UIBT-56 and UIBT-126). | Stays as written: `false` stays `false`. The install adds no link rows for stock items. `specificity` of the layout is not computed (test UIBT-226). [TEST] |
| `sys_update_name` of the record | Computed as `<table>_<sys_id>` when the payload has none. A payload value is stored as written (test UIBT-105). | Set by the platform | The build writes `<table>_<sys_id>` into every file, and the instance stores it (test UIBT-226). [TEST] |
| `sys_domain_path` with no element in the payload | `/` is stored, also on `sys_ux_page_property`, whose dictionary default is `global` (test UIBT-104) | The platform applied its defaults (section 18.6.3) | `/`, also on `sys_ux_page_property` (test UIBT-226). The same as a commit. [TEST] |
| Text of JSON fields | Stays as written | Stored again with sorted keys and an indent of four | Stays as written (tests UIBT-80 and UIBT-226) |
| Payload field rows and payload mapping row of a declarative action | Not made (tests UIBT-114 and UIBT-107). Optional: the action works without them, for the Form model and the List model. | The platform makes them. Do not write them (test UIBT-57). | Not made (test UIBT-226). `payload_field_table` of the definition is filled. [TEST] Whether the action works without the rows on this path needs a browser. [UNSURE] |
| `sys_ux_form_action` and `sys_ux_form_action_layout_item` of a form action | **Not made** (test UIBT-114). Write them, and the `sys_ux_m2m_action_layout_item` link row. | The platform makes them. Do not write them (tests UIBT-56, UIBT-59). It makes them on a later update of the assignment too (test UIBT-114). | **Not made**, also not on a later update of the assignment by an install. Write them, and the `sys_ux_m2m_action_layout_item` link row (test UIBT-226). [TEST] |
| `sys_declarative_action_assignment.specificity` | **Not computed** (test UIBT-114). An empty value empties the action bar of every form of the table. Always write it (section 18.6.6). | Computed on insert and on update | **Not computed** (test UIBT-226). It stays empty on the assignment, on `sys_ux_form_action` and on `sys_ux_form_action_layout`. Always write it on all three. [TEST] The effect of the empty value on a form was not looked at on this path. [UNSURE] |
| `sys_ux_page_registry.parent_app` left empty | Stays empty. "Enforce default parent app on creation" does not run (test UIBT-107). | Filled with the UXR Base Unified App (tests UIBT-13 and UIBT-10) | Stays empty. "Enforce default parent app on creation" does not run (test UIBT-226). [TEST] |
| A `sys_declarative_action_group` row | Accepted. The local update set records it as `sys_declarative_action_group_<sys_id>` (test UIBT-114). | Not tested [UNSURE] | Stored (test UIBT-226). Each install logs "Unknown field sys_update_name in table sys_declarative_action_group" in `syslog`. [TEST] |
| Route ACL pair (`sys_security_acl`, `sys_security_acl_role`) | Accepted with no elevated role (test UIBT-23-XML) | Refused with HTTP 403. Needs elevated `security_admin`. | `Acl()` installs it (test UIBT-80). A plain `Record()` on `sys_security_acl` installs too (test UIBT-226). |
| A row whose sys_id exists | Updated. A changed row needs `update_guid_history` (section 18.9.7). | POST gives HTTP 403 "Error during insert". Use PATCH. (test UIBT-00e) | Updated by the next install. The update does not raise `sys_mod_count` and does not change `sys_updated_on` (test UIBT-226). |
| A row removed from the source | Nothing is deleted without a `DELETE` row in the file (section 18.9.9) | Not compared | The build writes a `DELETE` file into `dist/app/author_elective_update/`. The next install deletes the row and writes a `sys_metadata_delete` row (test UIBT-226). Every later build writes the file again. [TEST] |
| Scope of the row | From the payload | From the URL parameter `sysparm_transaction_scope` (test UIBT-03) | The scope of the project (tests UIBT-80 and UIBT-226) |

**Rules that did not run on a Fluent install.** Tests UIBT-80 and UIBT-226 saw no effect of any of these rules: [TEST]

- "Enforce unique URL path", "Disallow >1 page registries per UX App" and "Check base url path depth".
- "Update Ux Route ACLs" and "Enforce default parent app on creation".
- "Calculate Data Broker API Name" and "UxPage Property Unique Name".
- "Setup UX Form Action Info", which makes the `sys_ux_form_action` row and the layout item.
- The two "Generate / Update ..." rules of the payload definition.
- The `specificity` rules of the assignment, the form action and the layout.
- The translation rules that build `required_translations`.

**Defaults are a different thing from rules.** A Fluent install applies the dictionary defaults, and a commit does not (test UIBT-226). [TEST] So the mark **D** of section 18.6 is a need on the update set path only. On the Fluent path a left-out D field gets its default. A field that only a business rule fills stays empty on both paths.

**`api_name` of an audience and of a client script include is a calculated field.** `sys_dictionary.virtual` is `true` for `sys_ux_applicability.api_name` and `sys_ux_client_script_include.api_name` (test UIBT-226). [TEST] A read computes `<scope>.<name>` when the stored column is empty. A query does not compute: `api_name=<value>` finds no such row. Only a Table API insert stored a value that nobody wrote. The commit rows of test UIBT-116 show the same: `api_name=global.UIBM T116 IncAuto` and `api_name=global.UIBM T116 Aud` find no row. So the older cell text "Filled" was wrong for a commit and for Fluent.

**Still open after test UIBT-226.** These points need a browser or another write path: [UNSURE]

- Which registry row takes a shared path after an install, and what the 4-part path and the second registry do at run time.
- Whether a page finds an audience or an include whose `api_name` is only computed.
- Whether a form and UI Builder treat the include with `sys_policy` = `read` as read-only.
- Whether the declarative action works without payload field rows and a mapping row on this path.
- Whether the install default or the script action sets `decision_type`. A read within 5 seconds of an install would split them.
- The Table API cells of "Enforce unique URL path", `NaN` and the group row. The update set cells of the two guard rules. The "Not compared" cells.

Seven rules follow for a transpiler.

1. Decide the write path first. The same row set is wrong on another path: rows are missing on one path and doubled on the other.
2. For update set XML and for Fluent, write every R field and every helper row. Neither path runs any of the rules tested (tests UIBT-104, UIBT-114 and UIBT-226). [TEST] For update set XML, write every D field too: a commit applied no default to the fields of test UIBT-104. A Fluent install applies the defaults (test UIBT-226). [TEST] `sys_security_acl.decision_type` gets `allow` some seconds after a commit, from a script action and not from the commit (test UIBT-F2). [TEST] `sys_app.license_model` also got a value on a commit; that cause is open. [UNSURE] So read every row back after a commit, and wait about one minute before you read an ACL row.
3. For the Table API, leave out the helper rows that the platform makes. After the write, read the rows back and compare parsed JSON.
4. On the update set path and on the Fluent path, do the checks of the rules yourself. Check that the path is free. Give one app config one registry row. Rename the route ACL when a route type changes.
5. On the update set path, check that each `api_name` of a broker or a client script include is free on the target. After the commit, read `sys_update_set_log` for rows with the status Error. A commit can drop a row and still say "committed" (test UIBT-116). [TEST]
6. On the Fluent path, do the same check before the install. After the install, read `syslog` for the text "Duplicate entry" from the source `com.glide.ui.ServletErrorListener`. An install can drop a row and still say "Installation completed" (test UIBT-226). [TEST] The install log, `sys_update_set_log` and `sys_upgrade_history_log` say nothing.
7. On the Fluent path, write `api_name` on every broker and every include. Write `specificity` on every assignment, form action and layout. Do not look for an audience or an include with a query by `api_name` when the value is only computed. [TEST]

### 18.8.2 The 57 business rules read in UIBT-136

Read-only case UIBT-136 read 57 business rules on 20 tables, with their conditions and scripts. [PDI] The full table, with every sys_id, is in `tests/uibt/UIBT-136/result.md`. The raw rows are in `tests/uibt/UIBT-136/reads/br_ux.json`. Nothing was written, and no rule was run.

| Table | Rules read | What they do |
|---|---|---|
| `sys_ux_macroponent` | 11 | 6 can abort: the two circular checks, the two controller limits, the blank shell block and "Keyboard Shortcut Validator". 3 set fields: "Extract translations from UX Macroponent", "Fomrat JSON on record update" and "Empty persistence config field". "Macroponent validator" never aborts. "Clear layout bounds on record update" runs after an update. |
| `sys_declarative_action_assignment` | 11 | 1 can abort ("Validate and Format Input Map JSON"). 5 set fields. 1 makes rows ("Setup UX Form Action Info"). 4 are display rules that only fill `g_scratchpad`. |
| `sys_ux_screen` | 6 | 2 can abort. 2 set fields. "Sync Screen name to Macroponent" is async. "Delete Macroponent" runs after the delete, not before. |
| `sys_ux_app_route` | 4 | 1 can abort. 2 run after an update. 1 runs before a delete. |
| `sys_ux_page_property` | 4 | 2 can abort (JSON check, session ping check). 2 set fields. |
| `sys_ux_extension_point` | 4 | 3 can abort. 1 formats JSON. |
| `sys_declarative_action_payload_definition` | 3 | "Verify Payload" aborts, on insert only. Two rules make and delete helper rows. |
| `sys_ux_controller` | 2 | 1 can abort. 1 formats JSON. |
| `sys_ux_app_config`, `sys_declarative_action_payload_field`, `sys_declarative_action_payload_mapping`, `sys_ux_client_script`, `sys_ux_client_script_include` | 1 each | A delete rule, a map update, and three translation rules |
| `sys_ux_addon_event_mapping`, `sys_uib_toolbox_component`, `sys_ux_app`, `sys_ux_interface`, `sys_ux_component_preset`, `sys_ux_controller_preset`, `sys_ux_dynamic_route_mapping` | 1 each | "Fomrat JSON on record update" |

All rows: [PDI].

Rules that this chapter did not have before the read: [PDI]

| Table | Business rule | When | What it does |
|---|---|---|---|
| `sys_ux_macroponent` | Clear layout bounds on record update | after update | Sets `sys_ux_layout_bounds.bounds` = `{}` on the first row whose `macroponent` is this page |
| `sys_ux_app_route` | Update par_dashboard name | after update | Only for the `app_config` `02dc36706f01011089060168e25b3691`: copies the route `name` to `par_dashboard.name` |
| `sys_declarative_action_payload_field` | Update Map when configurable changes | after update | Adds `<element>=<default_value>^` at the start of `payload_map` of every mapping of the definition |
| `sys_declarative_action_payload_definition` | Generate / Update Variables | after insert, update | The field rows get `element` = the key path joined with `@`, `internal_type` = `string`, `max_length` = 100 and `configurable` = `true`. The rule deletes fields that are no longer in the template. |
| `sys_declarative_action_payload_definition` | Generate / Update Map Records | after insert, update, order 200 | The mapping gets the label `<label> <model name>` and `payload_map` = `<element>=<default>^…^EQ`. The rule deletes mappings of models that are no longer listed. |
| `sys_declarative_action_assignment` | Add playbooks to scratchpad; Calculate CRUD warning on load; Set values for model in new assignments; Use Dynamic Evaluation property | display | They fill `g_scratchpad` for the form. "Set values for model in new assignments" copies the terms of `sysparm_fixed_query` into a new record. |
| `sys_ui_interaction`, `sys_ui_interaction_step_definition` | Format JSON on record update | before insert, update | The same formatter call as "Fomrat JSON on record update" |

The formula of "Set Specificity for records - DA", as the script states it: [PDI]

```text
specificity = (1 if sys_domain has a value)
            + 10 x (number of tables in the hierarchy of table; 0 for global)
            + (1 if view has a value)
            + (1 if workspace has a value)
```

Three points follow for a generator.

1. Three rules in the old "reject" list reject nothing: "Set action attributes", "onInsert - Set condition fields defaults" and "Empty persistence config field". On the update set path, write `action_attributes`, `read_access` and `required_user_role_names` yourself.
2. "Validate and Format Input Map JSON" is the only rule on `sys_declarative_action_assignment` that can abort. It acts only on the type `interaction`.
3. Two script includes are protected and were not read: `global.BuilderToolkitAPIGlobal` and `global.UXStarterExperiencePostOperation`. [UNSURE]

## 18.9 The update set XML wrapper

Chapter 16 describes the format in full. This section gives the part that a generator must write.

### 18.9.1 File layout

```xml
<?xml version="1.0" encoding="UTF-8"?><unload unload_date="2023-02-28 16:01:35">
<sys_remote_update_set action="INSERT_OR_UPDATE"> ... </sys_remote_update_set>
<sys_update_xml action="INSERT_OR_UPDATE"> ... </sys_update_xml>
<sys_update_xml action="INSERT_OR_UPDATE"> ... </sys_update_xml>
</unload>
```

In all 27 Share files the set element comes first. Then every row follows. The rows are in no dependency order. [SHARE] Our tests confirm that row order is free. A file with reversed and rotated rows previewed clean and committed. [TEST] One `<unload>` element may hold several `sys_remote_update_set` elements. Each loads as its own retrieved set. [TEST]

### 18.9.2 The set element

A real Global set, complete: [SHARE]

```xml
<sys_remote_update_set action="INSERT_OR_UPDATE">
<application display_value="Global">global</application>
<application_name>Global</application_name>
<application_scope>global</application_scope>
<application_version/>
<collisions/>
<commit_date/>
<deleted/>
<description/>
<inserted/>
<name>UI Builder API INtegration</name>
<origin_sys_id/>
<parent display_value=""/>
<release_date/>
<remote_base_update_set display_value=""/>
<remote_parent_id/>
<remote_sys_id>84d91059db552110e527c58605961905</remote_sys_id>
<state>loaded</state>
<summary/>
<sys_class_name>sys_remote_update_set</sys_class_name>
<sys_created_by>admin</sys_created_by>
<sys_created_on>2023-02-28 16:01:34</sys_created_on>
<sys_id>99983d25dbd5a110e527c586059619f4</sys_id>
<sys_mod_count>0</sys_mod_count>
<sys_updated_by>admin</sys_updated_by>
<sys_updated_on>2023-02-28 16:01:34</sys_updated_on>
<update_set display_value=""/>
<update_source display_value=""/>
<updated/>
</sys_remote_update_set>
```

| Field | Rule |
|---|---|
| `sys_id` | A new sys_id for the set. Every row names it in `remote_update_set`. |
| `remote_sys_id` | A second new sys_id. Rows do not use it. |
| `name` | The set name that the tester sees. |
| `state` | `loaded`. A child set in a batch has `in_hierarchy`. |
| `parent` | Empty. A child set in a batch holds the sys_id of the top set. |
| `remote_base_update_set` | Empty for a single set. In a batch, every member holds the sys_id of the top set. The top set holds its own sys_id. |
| `application` | `global`, or the app sys_id. The `display_value` is the app name. For a named app in global scope it is `global` (section 18.10). |
| `application_name` | `Global`, or the app name. |
| `application_scope` | `global`, or the scope string such as `x_1738992_forge`. |
| `application_version` | Empty for Global. For an app, its version. |

All rows: [SHARE].

A wrong `application_version` is harmless. [TEST] Tests T12/A-named and T12/A-scoped of prompt v1.0 (2026-11-29) wrote `1.0.0` for two apps whose version is `0.0.1`. The retrieved set took `1.0.0`, the preview gave 0 problems, the commit worked and no effect showed (`tests/prompt-v1/T12/A-named/result.md`). Still read the version in the pre-flight and write it, so that the file matches the target.

### 18.9.3 The row element

A real row, with the payload cut short: [SHARE]

```xml
<sys_update_xml action="INSERT_OR_UPDATE">
<action>INSERT_OR_UPDATE</action>
<application display_value="Global">global</application>
<category>customer</category>
<comments/>
<name>sys_ux_screen_bf6a9059db552110e527c5860596198c</name>
<payload><![CDATA[<?xml version="1.0" encoding="UTF-8"?><record_update sys_domain="global" table="sys_ux_screen"> ... </record_update>]]></payload>
<payload_hash>483221063</payload_hash>
<remote_update_set display_value="UI Builder API INtegration">99983d25dbd5a110e527c586059619f4</remote_update_set>
<replace_on_upgrade>false</replace_on_upgrade>
<sys_created_by>admin</sys_created_by>
<sys_created_on>2023-02-28 16:01:34</sys_created_on>
<sys_id>9998fd25dbd5a110e527c5860596191a</sys_id>
<sys_mod_count>0</sys_mod_count>
<sys_recorded_at>186934c096f0000001</sys_recorded_at>
<sys_updated_by>admin</sys_updated_by>
<sys_updated_on>2023-02-28 16:01:34</sys_updated_on>
<table/>
<target_name>Rest API default</target_name>
<type>UX Screen</type>
<update_domain>global</update_domain>
<update_guid>9a1b9c99fa552110e4545a4c0acece7f</update_guid>
<update_guid_history>9a1b9c99fa552110e4545a4c0acece7f:483221063,776a905953552110372175bb91f9a08e:923940037</update_guid_history>
<update_set display_value=""/>
<view/>
</sys_update_xml>
```

| Field | Rule | Evidence |
|---|---|---|
| `name` | `<table>_<sys_id>`. The same as the record's `sys_update_name`. **This form is a need.** With another text the preview cannot find referenced rows of the same set (test UIBT-105). | [SHARE] [TEST] |
| `action` | `INSERT_OR_UPDATE`. A delete row has `DELETE` here. The element attribute stays `INSERT_OR_UPDATE`. | [SHARE] |
| `type` | The table label, not the table name. See the list below. | [SHARE] |
| `target_name` | The display value of the record. Empty for m2m rows. | [SHARE] |
| `table` | Empty for most UX rows. On `sys_security_acl` and `sys_security_acl_role` it holds the ACL name. On `sys_ux_list` and action rows it holds the table that the record is about. | [SHARE] |
| `category` | `customer` | [SHARE] |
| `update_domain` | `global` | [SHARE] |
| `replace_on_upgrade` | `false` | [SHARE] |
| `remote_update_set` | The set's `sys_id`. | [SHARE] |
| `update_set` | Empty in a real export: `<update_set display_value=""/>`. The shared export file `Forge_IDE_v1.0.0.xml` has it on 171 of 171 rows. On dev435256 all 799 rows of loaded files have it empty (read-only case UIBT-130). Write the empty element. | [SHARE] [PDI] |
| `application` | The `sys_scope` of the payload record, with the app name as `display_value`. All 1339 rows with a `sys_scope` follow this. It can differ from the set element for a named app in global scope (section 18.10). | [SHARE] |
| `payload_hash` | A signed integer in real files. Optional. Nothing checks it: the wrong value `12345` imported, and the commit kept it. | [SHARE] [TEST] |
| `update_guid` | 32 hexadecimal characters on 394 rows. Empty on 975 rows. Optional for a first import: a set with empty `update_guid` and `update_guid_history` imported. A second import of a changed row needs both fields (section 18.9.7). | [SHARE] [TEST] |
| `action`, `sys_recorded_at`, `update_domain`, `replace_on_upgrade`, `sys_mod_count` | Optional. The smallest wrapper left them out. After the load the platform had set `sys_recorded_at`, `update_domain` = `global`, `replace_on_upgrade` = `false` and `sys_mod_count` = `0`. `action` stayed empty. | [TEST] |

`type` values for the tables of this chapter: [SHARE]

| Table | `sys_update_xml.type` |
|---|---|
| `sys_ux_page_registry` | UX Application |
| `sys_ux_app_config` | UX App Configuration |
| `sys_ux_app_route` | UX App Route |
| `sys_ux_screen_type` | UX Screen Collection |
| `sys_ux_screen` | UX Screen |
| `sys_ux_macroponent` | UX Macroponent Definition |
| `sys_uib_screen_test_values` | UIB Screen Test Values |
| `sys_ux_page_property` | UX Page Property |
| `sys_ux_client_script` | UX Client Script |
| `sys_ux_client_script_include` | UX Client Script Include |
| `sys_ux_event` | UX Event |
| `sys_ux_data_broker_transform` | Data Broker Server Script |
| `sys_ux_registry_m2m_category` | UX Application Category M2M |
| `sys_ux_addon_event_mapping` | UX Add-on Event Mapping |
| `sys_ux_applicability` | Audience |
| `sys_ux_applicability_m2m_list` | List Applicability |
| `sys_ux_applicability_m2m_screen` | Screen Applicability |
| `sys_ux_list_menu_config`, `sys_ux_list_category`, `sys_ux_list` | UX List Menu Configuration, UX List Category, UX List |
| `sys_declarative_action_assignment` | Action Assignment |
| `sys_declarative_action_payload_definition`, `_field`, `_mapping` | Action Payload Definition, Action Payload Field, Action Payload Mapping |
| `sys_ux_theme`, `sys_ux_style`, `m2m_theme_style`, `m2m_app_config_theme` | UX Theme, UX Style, UX Theme Style, UX App Theme |
| `sys_ux_form_action`, `sys_ux_form_action_layout_item` | UX Form Actions, UX Form Actions Layout Item |
| `sys_ux_m2m_action_layout_item` | Sys Ux M2m Action Layout Item |
| `sys_ux_m2m_action_assignment_action_config` | M2m Action Assig Ux Action Config |
| `sys_ux_theme_asset`, `sys_ux_theme_m2m_asset` | UX Theme Asset, UX Theme Assets |
| `sys_security_acl`, `sys_security_acl_role` | Access Control, Access Roles |
| `sys_user_role` | Role (test UIBT-09) |
| `sys_scope_privilege` | Cross scope privilege |
| `sys_app` | Custom Application |

We compared most values in this list with `sys_db_object.label` on our PDI. They are equal. [PDI] One differs. The label on our PDI for `sys_uib_screen_test_values` is "UIB Test Values". [TEST] The Share files say "UIB Screen Test Values". [SHARE] A change between releases is the likely cause. [UNSURE] A wrong `type` text causes no harm (test UIBT-105). [TEST] A file with "UIBM Wrong Label" on all 12 rows previewed clean and committed, and the page ran. The wrong text stays in the local `sys_update_xml` rows.

### 18.9.4 The payload

A real payload for a `sys_ux_screen` row: [SHARE]

```xml
<?xml version="1.0" encoding="UTF-8"?><record_update sys_domain="global" table="sys_ux_screen"><sys_ux_screen action="INSERT_OR_UPDATE"><active>true</active><app_config display_value="Rest API">d85a50d5db552110e527c586059619c6</app_config><description/><event_mappings>[ ]</event_mappings><macroponent display_value="Rest API default">736a9059db552110e527c5860596198b</macroponent><macroponent_config>{ ... }</macroponent_config><name>Rest API default</name><order>0</order><parent_macroponent display_value="Portal App Shell">b66bf1075b31101016fd7c1bf481c7a7</parent_macroponent><required_translations>[ ]</required_translations><rollback_screen/><screen_condition/><screen_type display_value="Rest API">376a9059db552110e527c58605961989</screen_type><sys_class_name>sys_ux_screen</sys_class_name><sys_created_by>admin</sys_created_by><sys_created_on>2023-02-27 14:31:45</sys_created_on><sys_domain>global</sys_domain><sys_domain_path>/</sys_domain_path><sys_id>bf6a9059db552110e527c5860596198c</sys_id><sys_mod_count>1</sys_mod_count><sys_name>Rest API default</sys_name><sys_overrides/><sys_package display_value="Global" source="global">global</sys_package><sys_policy/><sys_scope display_value="Global">global</sys_scope><sys_update_name>sys_ux_screen_bf6a9059db552110e527c5860596198c</sys_update_name><sys_updated_by>admin</sys_updated_by><sys_updated_on>2023-02-27 14:34:39</sys_updated_on></sys_ux_screen><sys_translated_text action="delete_multiple" query="documentkey=bf6a9059db552110e527c5860596198c"/></record_update>
```

Rules:

1. The root is `record_update` with a `table` attribute. Tables with a `sys_domain` field add `sys_domain="global"`. [SHARE]
2. The record element is named after the table and has `action="INSERT_OR_UPDATE"`. [SHARE]
3. The fields stand in alphabetical order in real files. [SHARE]
4. A reference field holds the sys_id as text. It carries the target's display value in a `display_value` attribute. [SHARE] `sys_package` also has a `source` attribute. [SHARE]
5. An empty field is a self-closed element, such as `<description/>`. [SHARE]
6. A trailing `<sys_translated_text action="delete_multiple" query="documentkey=<sys_id>"/>` follows the record on tables with translated fields. In the Share files it follows every `sys_ux_screen`, `sys_ux_screen_type`, `sys_ux_app_route`, `sys_ux_page_property`, `sys_ux_app_config` and `sys_ux_data_broker_transform`. [SHARE] It also follows most `sys_ux_event` rows: 74 of 76 on Share and 441 of 450 on GitHub. [SHARE] [GH] It occurs on `sys_ux_data_broker_rest`, `sys_ux_data_broker_graphql`, `sys_ux_data_broker_composite`, `sys_declarative_action_assignment`, `sys_ux_form_action` and `sys_uib_toolbox_component` too. [SHARE] [GH] It never follows `sys_ux_page_registry`, `sys_uib_screen_test_values`, `sys_ux_client_script`, `sys_security_acl`, `sys_security_acl_role`, `sys_ux_addon_event_mapping`, or the list and theme tables. [SHARE] [GH] It follows only 10 of 52 `sys_ux_macroponent` rows on Share. [SHARE] One hint exists for a macroponent. No record without a `description` element has the trailing element (0 of 149). Of the 474 records with a `description` element, 276 have the trailing element. [SHARE] [GH] So the element needs a release where the table has a translated `description` field. Read-only case UIBT-130 found the rule on dev435256: the field type decides. [PDI] A table with a field of type `translated_text` or `translated_html`, own or inherited, gets the element. A field of type `translated_field` alone does not. Section 18.9.8 has the detail. Why older shared files lack the element on `sys_ux_macroponent` is not proven. [UNSURE]
7. The payload is text inside `<payload>`. Two escape forms occur, often in one file: a `CDATA` section, or entity escapes such as `&lt;`. [SHARE] The choice has a rule. Write the payload in one `CDATA` section. If the payload text contains `]]>`, write the whole payload with entity escapes instead. A script field with its own `CDATA` section is the usual cause. All 1369 real rows follow this: 1058 `CDATA` payloads hold no `]]>`, and all 311 entity-escaped payloads hold one. [SHARE]
8. A script field inside an entity-escaped payload has its own `CDATA` section, written as `&lt;![CDATA[ ... ]]&gt;`. [SHARE]

The import tests show which of these rules the platform needs. [TEST]

- Rule 1: the `table` attribute is optional. The smallest wrapper had none.
- Rule 5: an empty field may be left out. A set without any empty element imported, on the 8 tables of the test.
- Rule 6: the trailing `sys_translated_text` element is optional.
- The element `sys_update_name` in the payload is optional. The committed rows had `<table>_<sys_id>` there. The platform computes this value. It does not copy `sys_update_xml.name` (test UIBT-105). [TEST] If the payload has the element, the commit stores its text as written. So the text must be `<table>_<sys_id>`.
- `sys_update_xml.name` must be `<table>_<sys_id>` (test UIBT-105). [TEST] A file with another text there gave 10 preview errors: "Could not find a record in `<table>` for column `<column>` referenced in this update". The form then had no "Commit Update Set" button. The same change on one row with no reference field previewed clean.
- The order of the payload fields does not matter. A file with every payload in reverse alphabetical order previewed clean and committed (test UIBT-105). [TEST]

Rule 7 answers a risk. JSON and scripts can hold the characters `]]>`. That text ends a `CDATA` section. The platform does not split such text. It changes to entity escapes for the whole payload. A generator should do the same, or use entity escapes for every payload. The Flow Designer project met a related problem: ids were replaced in plain XML but not inside encoded values. [TEST] Here the JSON is plain text, so one search finds every use of an id.

Display values become wrong in real files and cause no harm there. One Share row shows the display value "Clean" for a style that is now named "Cobalt Contrast UI". [SHARE] Test UIBT-105 proved it: a wrong `display_value` is harmless. [TEST] The file had a wrong value on all 18 reference fields, the ACL `type`, `operation` and role included. The preview was clean. After the commit every reference held the sys_id of the payload.

### 18.9.5 The smallest wrapper seen

One Share file was written by the ServiceNow CLI. Its set element has 13 fields in place of 28. Our notes say 14, but the file holds 13. Each row has 12 fields in place of 24. The 13 are `application`, `application_name`, `application_scope`, `application_version`, `description`, `name`, `state`, `sys_class_name`, `sys_id` and the four created and updated fields. The 12 are `application`, `category`, `name`, `payload`, `remote_update_set`, `sys_id`, `target_name`, `type` and the same four fields. Its `unload` element has no `unload_date` attribute. It has no `action`, `table`, `update_domain`, `payload_hash` or `sys_recorded_at`. Its `record_update` has no `table` attribute. [SHARE] We did not load that Share file. But our own file in the same small form loaded, previewed with 0 problems, committed and rendered. [TEST] The command that writes such a file is `generate-update-set` of the package `@servicenow/cli` (section 18.3.1). [NPM] We did not run that command, so we did not compare its output with this file. [UNSURE]

One more fact about `payload_hash` comes from our own generator. We computed the Java `String.hashCode` of a real payload from a Share file. The result was `601936097`. The file holds `-1544128193`. [TEST] So that formula is not the one the platform uses. The true formula is not known. [UNSURE] Test B1-04 ran: a wrong hash does not matter. [TEST]

The test saves give more data on the formula. On three rows that the platform wrote itself, the hash is not the Java `String.hashCode` of the payload. Removing up to six `sys_*` elements before hashing did not match either. Two saved versions of one screen row differ only in `sys_mod_count` and `sys_updated_on`. They have the same hash. So the hash ignores at least those two fields. [TEST]

A generator may write the small form. The full real form also works, and it is closer to what the platform exports.

### 18.9.6 Two scopes in one file

Three Share files hold a batch: one top set and child sets. The top set has `state` = `loaded`, an empty `parent` and `remote_base_update_set` = its own sys_id. It holds no rows in two files and 670 rows in the third. Each child has `state` = `in_hierarchy`, `parent` = the top set's sys_id, `remote_base_update_set` = the top set's sys_id, and its own `application_scope`. The top set element appears twice in all three files. [SHARE] One app uses this to ship 168 rows for its scope and 3 rows for Global in one file. [SHARE]

A speaker advises one scope per update set. [VID hAG4oN-2Cu4 4:20] So a generator needs the batch form whenever its output crosses scopes. The usual case is a scoped page with a Global server script.

### 18.9.7 A second import of the same rows

Test UIBT-00e imported the 12 rows of test UIBT-23-XML again, under the same sys_ids. One row was changed: the `layout` of the page. [TEST]

- **Without history.** Each row had a new `update_guid`, and `update_guid_history` held only that new value. The preview gave one error on the changed row: "Found a local update that is newer than this one". The dates in the file were newer than the local dates, so the dates are not the cause.
- **With history.** `update_guid_history` also named the `update_guid` of the first import. The preview gave 0 problems, and the commit worked. The page then showed the changed layout.
- **Unchanged rows never collide.** The 11 unchanged rows gave no problem in either file. Their `update_guid`, `payload_hash` and dates all differed from the first import.

The form of `update_guid_history` that worked has the newest entry first:

```
<new update_guid>:<new payload_hash>,<update_guid of the first import>:<payload_hash of the first import>
```

So a transpiler must keep the `update_guid` and the `payload_hash` of each row that it wrote. It needs them for the next file. Without the history, a person must accept the remote update for every changed row.

Test UIBT-113 narrowed this rule on 2026-11-28. [TEST]

- **A second import must name the `update_guid` of the CURRENT local version.** The preview asks only this: does `update_guid_history` in the file hold that value?
- **A UI Builder Save changes the local `update_guid`, even with no edit.** After such a Save, the generator's own last pair is not enough. The preview collides again.
- So read the current pair on the target before a second import. It is in `sys_update_xml`, with `name` = `<table>_<sys_id>`: the newest row that has an `update_set`. Read `update_guid` and `payload_hash`.
- The order of the pairs is free. A file with the old pair first and the new pair last previewed clean.
- "Accept remote update" works. The problem gets `status` = `ignored`, and the commit then writes the remote row.
- A commit of a second import replaces the whole row. It removes hand edits with no warning when the history names them.
- A wrong hash inside a history pair is not tested. [UNSURE]

Chapter 16, section 16.4.10, has the four cases. A commit of the second file also overwrites `sys_created_on` with the value in the payload. [TEST]

The test also gave two more type labels for `sys_update_xml.type`: "UX Client Script" for `sys_ux_client_script` and "UIB Test Values" for `sys_uib_screen_test_values`. Both are the `sys_db_object` labels on dev435256. [TEST]

### 18.9.8 What an export writes, read from the recorded rows

Read-only case UIBT-130 read all 3,351 `sys_update_xml` rows of dev435256. [PDI] No export was made through the UI. The counts use only payloads that the platform wrote: local rows whose `name` never occurs in a loaded file. The case settles three points for a generator.

**1. The `sys_translated_text` child element.** The rule is the field type. [PDI]

| The table, or an ancestor table, has | Child element | Examples |
|---|---|---|
| a field of type `translated_text` or `translated_html` | yes | `sys_ux_macroponent` 154 of 154, `sys_ux_screen` 151 of 151, `sys_ux_app_route` 142 of 142, `sys_ux_page_property` 102 of 102, `sys_ux_app_config` 48 of 48, `sys_ux_event` 32 of 32, `sys_ux_data_broker_transform` 4 of 4 |
| only fields of type `translated_field` | no | `sys_ux_page_registry` 0 of 48, `sys_ux_form_action_layout_item` 0 of 6, `sys_ux_style` 0 of 4 |
| no translated field | no | `sys_ux_client_script` 0 of 45, `sys_uib_screen_test_values` 0 of 143, `sys_security_acl` 0 of 82 |

The content of the record does not matter. The child is there with an empty `description`, and on `DELETE` rows. One table does not fit: `sn_sow_cfg_stg`, with 2 rows that an upgrade wrote. [PDI] Section 16.4.5 has the full count table. The import does not need the child (rule 6 above). [TEST] A generator that wants to match a real export writes it by this rule.

**2. The `sys_es_latest_script` child element.** It is a copy of the record's row in the table `sys_es_latest_script`. [PDI] That table has the fields `id`, `table` and `use_es_latest`.

| How the script record was saved | Row in `sys_es_latest_script` | Child in the payload |
|---|---|---|
| A form save | yes, made in the same second | present |
| A Table API write | no | absent |
| An update set commit of a payload without the child | no | absent |

The check: 3 of 3 records with the child have the row, and 6 of 6 without the child have none. [PDI] So a generator can leave the child out. The record then looks like a Table API write.

**3. `sys_update_xml.update_set`.** It is empty in a real export, and `remote_update_set` is filled. [SHARE] [PDI] A local row has the reverse: `update_set` filled and `remote_update_set` empty (2,552 of 2,552 rows). [PDI]

Still open after this read: [UNSURE]

- A UI export of one row for each UX table was not made. It needs a write or a download.
- The payload that the platform writes for a change to `sys_declarative_action_group` is not seen. The one recorded row is the commit copy of the file of test UIBT-114.
- Why the parent element appears more than once in a batch file is not known. The instance has no batch.

### 18.9.9 Deletes, data rows, preview errors and what a commit fills

Tests UIBT-116 and UIBT-131 and the Share imports of 2026-11-28 add these wrapper facts. [TEST]

| Row in the file | What the commit does | Test |
|---|---|---|
| A `sys_update_xml` row with `action` = `DELETE`; the payload element has `action="DELETE"` | Deletes the target record. The local update set holds the `DELETE` row. | UIBT-131 |
| A `DELETE` row for a record that never existed on the target | Nothing. The preview marks it `commit` / `delete` with no problem. | Share imports |
| A `DELETE` row for a record that was changed locally after the time stamp of the file | Preview error "Found a local update that is newer than this one". "Accept remote update" solves it. | UIBT-131 |
| A `sys_metadata_delete` row, carried as an ordinary `INSERT_OR_UPDATE` update | Inserts the `sys_metadata_delete` row. It deletes NOTHING. The named record still exists. | UIBT-131 |
| A `sys_metadata_link` row whose `payload` holds a full `record_update` document | Creates the link row and the wrapped data row. Tested with `sys_ux_metrics_app`. | UIBT-131 |
| A row of a table that the target lacks | Preview error "Could not find a table <name> this update requires", `disposition` `table_not_found`. The only action is "Skip remote update". The form has no commit button while an error is open. After the skips the rest commits, and the set counts the skipped rows as "Collisions". | UIBT-105, Share Drawer file |
| A second row with an existing `api_name` on `sys_ux_data_broker*` or `sys_ux_client_script_include` | The row is DROPPED. 0 preview problems, state "committed". The error is only in `sys_update_set_log`. The local update set still holds the `sys_update_xml` row. | UIBT-116 |

**What a commit fills, as one list.** [TEST]

| Field | Filled by a commit? |
|---|---|
| `sys_ux_client_script_include.api_name` | shown, not stored. A read computes `global.<name>` in Global and in a named global application. A query by `api_name` finds no row (test UIBT-226). |
| `sys_ux_applicability.api_name` | shown, not stored (the same calculated field; test UIBT-226) |
| `sys_ux_data_broker*.api_name` | no. It stays empty. |
| `sys_ux_page_property.unique_name` | no. It stays empty. |
| `sys_update_name` | yes, when the payload has none |
| `sys_created_on`, `sys_updated_on` | yes, with the commit time, when the payload has neither |
| `sys_name` | yes, when missing or empty |
| `sys_security_acl.decision_type` | empty at the commit; `allow` about 10 seconds later, set by the script action "Update ACL default decision_type" (test UIBT-F2). [TEST] |
| `sys_app.license_model` | got `none`. Cause not looked into. [UNSURE] |
| `required_translations`, `specificity`, dictionary defaults of the UX tables | no |

The smallest wrapper of section 18.9.5 is now proven through to a commit. It has no `action`, no `payload_hash`, no `update_guid` and no audit dates. [TEST]

A preview does not look inside JSON. A page that names a component, an app shell, two data brokers and a client script in `composition` and `data` got 0 preview problems with no check of any of them. [TEST] Reference checks on JSON are the job of the generator.

**A page delete needs four DELETE rows.** [TEST] **Delete page** in UI Builder 30.1.12 deletes only the `sys_ux_app_route` row, although its dialog says the variants are deleted too (test UIBS-15). The `sys_ux_screen_type`, the `sys_ux_screen` and the `sys_ux_macroponent` stay as orphans. So a generator that removes a page must write a `DELETE` row for each of the four records, and one for the `sys_uib_screen_test_values` row when it exists. A variant delete in the builder removes `sys_ux_screen` and `sys_ux_macroponent`.

**An ACL row needs three fields that have dictionary defaults.** [TEST] A commit applies no default to `sys_security_acl.active` and `sys_security_acl.admin_overrides`; both stay `false`. `sys_security_acl.decision_type` is empty at the commit and becomes `allow` about 10 seconds later, through the script action "Update ACL default decision_type" (test UIBT-F2). Write all three.

**Never write `sys_policy`.** [TEST] A commit stores `<sys_policy>read</sys_policy>`. The macroponent is then read-only, also for `admin`, and the Table API cannot clear the value (test UIBW-03).

## 18.10 Scope handling for the three cases

Chapter 14 gives the full picture. This table gives what a generator writes.

| Item | Case 1: Global | Case 2: named app in global scope | Case 3: `x_` scoped app |
|---|---|---|---|
| `sys_scope` on each row | `global` | the app's sys_id | the app's sys_id |
| `sys_scope` display value | `Global` | the app name | the app name |
| `sys_package` on each row | `global`, `source="global"` | the app's sys_id | the app's sys_id, `source` = the scope string |
| Scope string | `global` | `global` | `x_<vendor>_<app>` |
| `api_name` prefix | `global.` | `global.` | `x_<vendor>_<app>.` |
| `unique_name` first part | `global` | `global` is what the business rule writes (test UIBT-116). Two real files have the app sys_id (section 18.7.5). | `x_<vendor>_<app>` |
| Event api names in JSON | `global.<EVENT>` | `global.<EVENT>` | `x_<vendor>_<app>.<EVENT>` |
| Runtime URL | `/now/<path>/` | `/now/<path>/` | `/x/<vendor>/<path>/` |
| Route ACL name | `now.<path>.*` | `now.<path>.*`. UI Builder reads this name and shows its role (test UIBT-116). What the create dialog of UI Builder writes is not tested. | `x.<vendor>.<path>.*` |
| Set element `application` | `global` | `global` in 3 real files; the rows carry the app's sys_id | the app's sys_id |
| Set element `application_name` | `Global` | `Global` | the app name |
| Set element `application_scope` | `global` | `global` | the scope string |
| `sys_update_xml.application` on each row | `global` | the app's sys_id | the app's sys_id |
| App record needed on the target | no | yes | yes |

Evidence by column: case 1 [TEST] [SHARE]; case 2 [TEST] [SHARE]; case 3 [TEST] [SHARE].

Notes for each case.

**Case 1, Global.** UI Builder lets a user create an experience in Global on our PDI and shows no warning. [TEST] Every field of every row is known from our test.

**Case 2, a named app in global scope.** The rows carry the app's own sys_id in `sys_scope` and `sys_package`, not `global`. [TEST] A real Share app of this kind confirms it. [SHARE] Things keyed on the scope string read `global`. Things keyed on the sys_id read the app. So:

- **Names cannot collide with true Global rows for brokers and includes (test UIBT-116).** [TEST] A broker `global.Lanes` in the app and a broker `global.Lanes` in Global would share one `api_name`. The database refuses that. `sys_ux_data_broker` (with its child tables) and `sys_ux_client_script_include` have a unique index on `api_name`.
  - The Table API answers HTTP 403 for the second row.
  - An update set commit DROPS the second row. It still says "committed", with 0 preview problems. The error is only in `sys_update_set_log`: `Duplicate entry 'global.UIBM T116 Lanes' for key 'api_name'`.
  - The first writer wins. A page that names the dropped include by sys_id still gets the first row under the shared key.
  - A commit writes a second audience with the same shown `api_name`. The Table API refuses it. The dictionary says `unique` = `true` for `sys_ux_applicability.api_name` too. The commit rows clash on nothing, because their stored columns are empty (test UIBT-226). [TEST]
  - A Fluent install DROPS the second row in the same silent way. The install log says "Installation completed". The error is only in `syslog`, source `com.glide.ui.ServletErrorListener` (test UIBT-226). [TEST]
  - An include clashes only when both rows have a stored `api_name`. After a commit or an install the stored column is empty unless the file wrote the value. So two includes can show one `api_name` (test UIBT-226). [TEST]
  - So a generator for case 2 must check both name fields against the target. It must read `sys_update_set_log` after a commit and `syslog` after a Fluent install.
- A case 2 update set imports like the other cases. All rows get `sys_scope` = `sys_package` = the app sys_id, and the local update set is in the app (test UIBT-116). [TEST]
- The business rule writes `unique_name` as `global.<registry sys_id>.root.global.<name>` in case 2 (Table API insert, test UIBT-116). [TEST] A commit leaves an omitted `unique_name` empty.
- A query `sys_scope=global` does not find the app's rows. A query `sys_scope.scope=global` finds them. [TEST]
- The `ux_route` ACL name was not observed for this case. The create script of 18.7.8 would write `x.<company code>.<path>.*`, because the selected application is not Global. [PDI] The rename rule of 18.7.8 gives `now.<path>.*`, because `global` has fewer than three parts. [PDI] The URL is `/now/<path>/`. Test UIBT-116 wrote the ACL `now.uibm-t116.*` with `canvas_user` in the app. UI Builder shows Roles "canvas_user" for the experience. So UI Builder reads `now.<path>.*` in this case. [TEST] Whether the run time enforces that name for a user without the admin role needs a second user. It was not run. [UNSURE]
- Test UIBT-03 wrote set A into this app through the Table API. The URL parameter `sysparm_transaction_scope` put all rows in the app. The URL prefix is `/now/`. UI Builder shows the scope "UIBM Scope Test B GlobalApp" for the experience. [TEST] The test created no route ACL.
- UI Builder shows this app apart from Global in its application picker. [PDI] "UIBM Scope Test B GlobalApp" is its own entry there. [PDI]

![The UI Builder application picker with the filter "UIBM". The named global app "UIBM Scope Test B GlobalApp" is its own entry.](../images/req-ch18-04.jpg)

**Case 3, an `x_` scoped app.** The URL prefix is `/x/<vendor>/`. The Fluent documentation gives `/now/<path>`, and that is wrong for an `x_` app on our PDI. [TEST] [SDK]

The import test proves this case for a hand-made set. All rows had `sys_scope` and `sys_package` = the app `x_906694_tt10`. The route ACL name was `x.906694.uibm-it-1s.*`. The set previewed with 0 problems and committed. The page rendered at `/x/906694/uibm-it-1s/home`. [TEST] The app record already existed on the PDI. UI Builder showed two things for this experience. [TEST]

- The experience page showed "No roles found" under Roles. The ACL and its `canvas_user` row exist. A scoped experience that UI Builder made itself shows the same text. So the file is not at fault. Test UIBT-80 saw the same for a Fluent app: the `ux_route` ACL `x.906694.uibm-t80.*` installed, and UI Builder still showed "No roles found". [TEST] Test UIBT-112 found the cause: UI Builder looks up `now.<path>.*` in every scope. The ACL works at run time (test UIBT-106). [TEST]
- The editor showed the banner "Different application scope. The page is in TT10 Scoped Test." It offered the button "Edit in original scope". UI Builder was in Global at that time. We did not switch scope and did not save.

More rows are needed around the UX rows:

- The `sys_app` row must exist on the target, or the set must carry it. Scoped Share sets carry it. [SHARE]
- App roles have names with the scope in front, such as `x_961977_dev_base.dev_base_user`. [SHARE]
- Server scripts that touch other scopes need `sys_scope_privilege` rows. [SHARE] Test UIBT-120 shows when the platform makes them. With `runtime_access_tracking` = `permissive` the first run of a broker script made 7 rows. With an empty tracking value it made none, and the scripts ran the same way. A named global application got none. [TEST]
- Cross-scope facts of test UIBT-120, all as `admin`. [TEST] A `package_private` client script include imports across scopes. `private` = `true` on a broker is a picker flag only: a page of another scope binds it by sys_id. A scoped script cannot insert into a table with `create_access` = `false`: `insert()` returns null with no error. A row that a scoped broker script inserts lands in Global.
- List each include in `sys_ux_client_script.includes` of the script that uses it. `imports` is filled for the whole page, and only with includes that some script of the page lists. [TEST]
- A script that a scoped app may not run goes into a Global child set. One Share app does this for a broker that calls `gs.setCurrentApplicationId`. The scoped page names that broker by sys_id like any other. [SHARE]

**Adding to a store workspace.** Two Share apps add a page to a shipped workspace with rows only. They write a route, a screen collection, a screen and a macroponent. The route and screen point at the workspace's own app config. [SHARE] The rule from those files: never ship the workspace's own page properties. One Share app ships the whole `chrome_toolbar` of a store workspace to add one button. That replaces the toolbar on the target. [SHARE] Test UIBT-14 confirms the method. Five new Global rows on the app config of Service Operations Workspace gave a page at `/now/sow/uibm-t14`. It opens as a workspace tab and in the editor. The store rows were not touched. [TEST]

**The builder's side effect.** UI Builder writes default `chrome_header` and `chrome_footer` rows when someone opens an experience that lacks them. The rows land in the application that is selected in the builder. [TEST] So a tester must select the right application before the first open. A generator that writes both rows avoids the problem. In the import tests the sets held both rows. UI Builder then wrote nothing on open, in Global and in the scoped case. [TEST]

## 18.11 What is known to break

Each item names a failure that a source shows or reports.

1. **Invalid JSON in a page field.** The component or the whole page disappears. [VID T4s4rCz5iVw 20:50] Our test confirms it for `composition`. Preview and commit gave no message. The runtime showed "No content available." The editor showed "No URL and/or Screen". [TEST]
2. **A node whose `slot` does not fit its parent.** The component disappears. [VID T4s4rCz5iVw 31:55]
3. **A script id in the page with no script row.** A real Share app has seven such ids. The export gave no error. [SHARE]
4. **A script row whose `macroponent` is not set.** The scripts were "not connected" until the field was set. [VID 47FcXL8MEJw 3:26]
5. **A copy that keeps old ids.** A shared copy script gives new ids to script rows but leaves the old ids in `composition`. The copy runs the source page's scripts. [SHARE]
6. **A screen or route with the wrong `app_config`.** The other experience's page shows. [VID T4s4rCz5iVw 6:55]
7. **A missing required parameter in the URL.** The result is a 404 page. [VID QjHOqdHRybk 39:34] Test UIBT-05 showed "Page not found" for it. [TEST]
8. **A missing or wrong landing path.** With no landing path the URL gives "Page not found". [VID Ps2r2KlCA-U 11:45] A landing path that matches no page fails too. [VID lkPvRoFqmXs 13:25] Tests UIBT-01 and UIBT-03 confirm it: an experience with no route for its landing path shows "Page not found". [TEST]
9. **A `chrome_toolbar` page property with `type` = `string`.** The side navigation does not render until the type is `json`. [VID z27BOcWKqQM 6:31] The rule "the type must be `json`" is per property name, not general. It holds for `chrome_toolbar`, and UI Builder 30.1.12 writes that row with `json` (test B1-16). [TEST] The builder itself writes `alert_auto_dismiss_config` with `type` = `string` and a JSON text, and SOW has the same. So write each property with the type that the builder uses for that name.
10. **A transform broker with no `ux_data_broker` ACL.** The call fails. [VID 4IXL7Ki2oxI 5:48] Test UIBT-27 confirms it. The broker fails for every user, also for `admin`. An ACL with the operation `read` fails the same way. The failure is a status 403 inside an HTTP 200 answer, and the page shows no error (section 18.6.4). [TEST]
11. **A broker that writes and runs eagerly.** It writes on every page load. [VID KhySvnQ0j28 20:01]
12. **A declarative action with a missing link.** Four faults give a button that does nothing. They are a missing add-on event mapping, a wrong `source_element_id`, a wrong `parent_macroponent` and a missing handled event. [VID gIePb4VuGaY 14:17] Test UIBT-57 confirms the first two. The button did nothing and logged nothing. [TEST]
13. **Missing side-effect rows.** Payload field rows, payload mapping rows, form action rows and layout items do not exist unless the set carries them. [PDI] [VID TyFm1DI_8qE 11:51] This is true for an update set and for a Fluent install (test UIBT-226). On a Table API insert the platform makes them, and a second copy doubles them (section 18.8.1). [TEST]
14. **A viewport with no load handler.** The page shows "No content available". [VID d7mRHjudA7w 9:47] Test UIBT-12 narrows this. The text shows in the viewport at the parent URL. The URL `/home/sub/child` does not load the child into the viewport: it opens the child as its own full-size screen and hides the parent (test UIBT-117, section 18.6.2). [TEST]
15. **A handler whose target is gone.** A deleted modal or an empty link target fails with no message. [VID 9pZ3WQDjwVs 5:08]
16. **Two variants with the same order and no condition.** One of them takes all users. [VID 6g1_HkNGSUo 1:41] It is the screen with the lower `sys_ux_screen.sys_id` (test UIBT-109, 5 of 5 routes). [TEST]
17. **A link in a set that points outside the set.** One Share theme links a style that is neither stock nor shipped. [SHARE]
18. **Rows for other experiences in the set.** One Share app ships `chrome_footer` rows for two unrelated experiences by accident. [SHARE]
19. **A dependency on a store app.** Page rows that name a store workspace's app config need that app on the target. [SHARE]
20. **An image asset as XML only.** A theme logo needs its attachment parts. [SHARE] A logo shows only when `sys_ux_page_registry.parent_app` is empty and the page is served alone. Tests UIBT-62 and UIBT-63 proved this rule on UI Builder 30.1.12 on dev435256 (section 18.6.7). [TEST] One speaker's theme image never showed. That is an older observation, and the video names no cause. [VID 3KDrbJK25FA 22:44]
21. **Edits in the wrong scope.** Records become read-only and previews are blank. [VID Q2WfNusHfm4 3:05]
22. **A record-level write behind an open editor.** The editor's next Save overwrites it, with no banner and no dialog. Our test proved it for Table API writes by the same user and by a second user. [TEST] A video says the same. [VID 5c1Jn3ZhxgI 16:35] The conflict check of UI Builder covers only saves that another user makes inside UI Builder (Chapter 16, section 16.10.2). [TEST]
23. **A cache that hides correct rows.** Speakers flush with `cache.do`, reload UI Builder and log in again before they judge a result. [VID lkPvRoFqmXs 0:50] [VID UdicyG8LdyY 35:30]
24. **A recipe that a release changed.** A hand method for record page tabs stopped working on a later standard record page. [VID nJF6zyjL0M0 16:00]
25. **Styling after a hand copy.** One speaker had to save again in UI Builder to repair the styling of a copied page. [VID sU6qnKndb0o 8:22]
26. **An imported repeater.** A repeater written through the Table API works in the editor. In test UIBT-33 it rendered three items, on UI Builder 30.1.12 on dev435256. The editor selected it, deleted it and restored it with Undo. [TEST] One speaker could not select or delete an imported repeater in the editor. The video may describe an older version or a slip. [VID cdXXnohwDyY 18:01]
27. **A Fluent install as the write path.** `api_name` on brokers and `unique_name` on page properties stay empty. [TEST] The install keeps both values when the source writes them (tests UIBT-81 and UIBT-82). [TEST] `specificity` is not computed, and no helper row of an action is made (test UIBT-226). [TEST] Dictionary defaults are applied. [TEST]
28. **A fallback variant with an audience.** One speaker gives this rule: give the fallback variant a higher order and no audience. [VID n5D6_2fdnP8 4:01]
29. **A variant condition with a wrong form.** A condition with `==` or a condition on an optional parameter does not match. [VID d12QpbiARCs 3:06] [VID d12QpbiARCs 5:39]
30. **A nested page with no screen condition.** It shows on every record page. [VID 3V8yWfdAf48 7:30]
31. **A binding that a preset overrides.** On a page with a controller, a preset can replace a written binding. [VID 0e8Xkr5okbM 46:54]
32. **A page collection tab with no icon.** The tab does not show in a tab strip that shows icons only. [VID gIePb4VuGaY 2:44]
33. **A custom component event that the component row does not list.** UI Builder cannot map the event until `sys_ux_macroponent.dispatched_events` of the component names it. [VID kiT_9OGvX5A 9:11]
34. **Losses in UI Builder itself.** Speakers saw the editor drop event mappings on a duplicated variant, and drop handler payload values after a save. [VID NjvDtO5U8X0 5:48] [VID PwZLd2phUZQ 46:37] So read the rows back after each save in the editor.
35. **A forced component deploy into a scope with pages.** The command `snc ui-component deploy --force` deletes `sys_ux_macroponent` rows in the target scope. It deletes every such row that is not part of the component build. Pages are such rows. [NPM] A test proved the delete with a decoy page row and with a live page variant. [TEST] The deploy gave no warning, and the page URL showed the next variant with no error. [TEST] Never use `--force` in a scope that holds pages.
36. **Stale links that export with no error.** The Cafeteria app ships a test values row and a screen with a stale link. Both point at a screen collection with no route. The app also ships a route that points at the app config of another app. The export has no check for this. [GH] So a test that only imports the XML does not catch a missing route. Open the URL too.
37. **A template copy that still points at the platform.** A copied page keeps three things of its template: the declarative actions, the screen collections and the relay event names. [GH] Section 18.6.8 lists them. Its viewport names the default route `list_modal_page`, and the app has no route of that name. Whether the platform resolves it is not known. [UNSURE] Test UIBT-117 did not settle it. A hand-made Viewport Modal did not open in two forms.
38. **A walker that reads only the top level of `composition`.** It misses the children in `overrides.composition`. Then the self-check passes a page with broken ids below the top level. [GH]
39. **A copied script as a pattern.** One platform script in the Cafeteria copy emits an event with three variables that the function never defines. [GH] Do not take a copied platform script as proof of a correct handler.
40. **A layout with no `version` key.** The page is blank at runtime: the layout element `sn-layout` has no size. The editor opens in the old layout mode with a red "Update layout" button. [TEST]
41. **An empty `layout` field on a page with content.** The runtime renders the content. The editor canvas shows "Ready, set, build" and no content, but the content tree lists the node. [TEST]
42. **A layout with no `flex-direction` style.** A heading became a row item of 180 pixels in place of the full width. [TEST]
43. **A node with no `elementLabel`.** The page renders, but the row in the content tree has no name. [TEST]
44. **Empty generated names after a commit.** A commit does not fill `sys_ux_data_broker_transform.api_name` or `sys_ux_page_property.unique_name`. [TEST] No harm showed for `unique_name`, at runtime or on a UI Builder visit (test UIBT-103). [TEST] The effect of an empty `api_name` at runtime is not known. [UNSURE] A broker with `api_name` set runs (test UIBT-81). [TEST]
45. **A very small node in the editor.** The smallest node gave one console error from a UI Builder assistant rule: "Scripted Rule unexpectedly failed". The rule expects the key `eventMappings` on every node (test UIBT-102). The rule is "Remove orphaned page event handlers". The editor still worked, but the error comes back on each open, and a Save does not add the key. [TEST] The script line confirms it: `const em = api.ruleElement.eventMappings; em.forEach(...)`, with no check for a missing key (read-only case UIBT-136). [PDI] A second rule fails the same way on a node with no `elementId`: "All element must have a valid id" reads `el.elementId.length`. [PDI]
46. **A flat `styles` map on a node.** It styles the component at runtime. But UI Builder 30.1.12 does not show it on the stage or in the Styles panel. Write `{"default":{...}}` (test UIBT-41). [TEST]
47. **A second import of a changed row with no history.** The preview gives the error "Found a local update that is newer than this one". Write `update_guid_history` (section 18.9.7, test UIBT-00e). [TEST]
48. **Helper rows written twice.** On a Table API insert the platform makes the payload field rows, the payload mapping row, the `sys_ux_form_action` row and the layout item. A generator that writes them too doubles them (tests UIBT-56 and UIBT-57). [TEST]
49. **A text compare of JSON after a Table API write.** The platform stores the JSON again with sorted keys and an indent of four. A text compare then fails for a correct row. Compare parsed JSON. [TEST]
50. **A workspace theme inside the Unified Navigation shell.** The `m2m_app_config_theme` row is stored but nothing changes. The page asks for the theme of its parent app, so the shell theme wins. This is not a cache effect. The row works only when `sys_ux_page_registry.parent_app` is empty and the page is served alone (tests UIBT-62 and UIBT-63, section 18.6.7). [TEST]
51. **A `view` page property that names no view.** The value `workspace-<app config sys_id>` of `Workspace()` names no `sys_ui_view`. The form shows the default view (test UIBT-54). [TEST]
52. **A sidebar route on the `Workspace()` record page.** That page has no viewport `contextual_sidebar`, so no tab shows (test UIBT-64). [TEST]
53. **A declarative form button with no layout.** In a new workspace the button did not show at first. It showed when the action configuration had a `sys_ux_form_action_layout` row for the table and a link row (test UIBT-56). [TEST]
54. **A formula `LEN` on a string.** `LEN` counts the items of an array. It returns 0 for a string. Use the address path `["name","length"]` for a string length (test UIBT-29). [TEST]
55. **A data resource count after `EXECUTE`.** The count does not refresh by itself. Add a `REFRESH` operation (test UIBT-26). [TEST]
56. **An experience with no page.** Its URL shows "Page not found", not "No content available." (test UIBT-01). [TEST]
57. **A POST for a row that exists.** The Table API answers HTTP 403 "Error during insert". Use PATCH for an update (test UIBT-00e). [TEST]
58. **An experience insert with no `parent_app`.** The rule "Enforce default parent app on creation" fills the UXR Base Unified App. The page then has no frame and no styles at all (test UIBT-63). Always send `parent_app`. A PATCH to an empty value after the insert stays empty. [TEST]
59. **A change of the shell after the insert.** A PATCH of `sys_ux_page_registry.root_macroponent` gets HTTP 403 when `admin_panel_table` is `sys_ux_app_config`. The rule is "Prevent app shell ui update" (test UIBT-63). [TEST] The rule "Disallow >1 page registries per UX App" also exists. Test UIBT-138 tested it: a second registry row for one app config gets HTTP 403. The rule "Check base url path depth" refuses a `path` with more than 2 parts, also with HTTP 403. [TEST]
60. **A theme logo in a workspace.** The logo showed only in a Portal App Shell experience with an empty `parent_app`. On the Workspace App Shell it never showed (test UIBT-63). [TEST]
61. **A Workspace App Shell experience with an empty `parent_app`.** It is still served inside the Unified Navigation frame, with the shell theme (test UIBT-63). [TEST]
62. **A list action on the platform list page.** A UXF client action on a list needs an add-on event mapping for the page that holds the list. On the platform list page the button shows and does nothing, with no message. A List component on a custom page also needs `actionConfigId` (test UIBT-58b). [TEST]
63. **A view template with no `cardLabel` or `buttonLabel` mapping.** The insert of the `sys_ux_composite_data_template` row queues two warnings about accessibility. The row is stored and the cards render (test UIBT-65). [TEST]
64. **A shell theme applied with the property only.** `glide.ui.polaris.theme.custom` did nothing on dev435256, because `m2m_app_theme` has rows. Write an `m2m_app_theme` row (test UIBT-61). [TEST]
65. **A theme preference written as a row.** The running session does not read a `sys_user_preference` row that the Table API wrote. The theme of a logged-in user does not change (test UIBT-61). [TEST]
66. **A preference for a theme that is not published.** The preference `glide.ui.polaris.theme` has no effect without an `m2m_app_theme` row for the theme (test UIBT-61). [TEST]
67. **Two theme rows on one experience.** Only the `m2m_app_config_theme` row with the lowest `order` is used. The second theme adds nothing (test UIBT-63). [TEST]
68. **A wrong direction of `order`.** High wins on `m2m_theme_style`. Low wins on `m2m_app_theme` and `m2m_app_config_theme` (tests UIBT-61, UIBT-63 and B1-19). [TEST]
69. **A shell event as a direct target, in a file that must match the builder.** The builder writes a relay row, the relay in `dispatched_events` and a screen mapping for every shell event (test B1-07). [TEST] A direct target to `sn_canvas_core.NAV_ITEM_SELECTED` does work at runtime (test UIBT-34). But a later Save of the handler in the editor writes the relay form.
70. **A modeless dialog handler written as an `EVENT` target.** The builder writes `DATABROKER_OP` targets on `modeless_dialog_controller` for the five outer handlers (test B1-08). [TEST] The `EVENT` form was not tested.
71. **A viewport modal with the old `definition.id`.** UI Builder 30.1.12 writes a Custom modal with a headless viewport child. It does not write `61c315e9ccb8970546c30f3e2da41a32` (test B1-08). [TEST] The docs say that legacy viewport modals cannot be upgraded. [DOC]
72. **A related list tab on a page with no Form controller.** The editor refuses it: "Record/Form controller required". The `REPEATER` of the tab binds to `record.relatedLists` (test B1-15). [TEST]
73. **A page with a required URL parameter and no test value.** The editor shows "Missing test values for URL parameters" in place of the page. Save and Preview are disabled until a value is applied (test B1-14). [TEST]
74. **A preset removed in the editor.** The node then holds every former preset property as a literal with a sample value, such as "Example Section". A later preset upgrade does not reach the node (test B1-10). [TEST]
75. **A component deleted by a generator that leaves its property script row.** The builder deletes the `sys_ux_client_script` row of the type `transform` with the component (test B1-13). [TEST] A generator that leaves the row makes a row with no owner.
76. **A field left out of an update set payload.** A commit applies no dictionary default. A boolean reads `false`. Without the `active` elements the experience shows "Page not found" (test UIBT-104). [TEST]
77. **A path that exists.** A commit does not run "Enforce unique URL path". The preview shows no problem. Two experiences then share one path, and the first one is not reachable by URL (test UIBT-104). [TEST]
78. **A route renamed by update set.** A commit does not run "Update Ux Route ACLs". The route-level ACL keeps the old name (test UIBT-104). [TEST]
79. **Two page properties with one name, or two routes with one `route_type`.** `order` breaks no tie. The row with the higher sys_id wins (test UIBT-103). [TEST]
80. **A `sys_update_xml.name` that is not `<table>_<sys_id>`.** The preview cannot find referenced rows of the same set and reports one error for each reference (test UIBT-105). [TEST]
81. **An `EVENT` target with `sysId` = `null`.** It runs. But UI Builder reports one error issue for each such target (test UIBT-101). [TEST]
82. **A plain string alert `content` in a stored payload.** A UI Builder Save rewrites it to `translate(<text>)`, and the alert then shows that text (test UIBT-101). [TEST]
83. **A root node outside `layout.default.items`.** The node gets a box of 0 by 0 pixels. The user does not see it (test UIBT-102). [TEST]
84. **A column section with no `scratchPad`.** It renders. But the editor shows a plain Container and no column controls (test UIBT-102). [TEST]
85. **An event trigger with no `sys_ux_event` row.** 25 of 1,781 `dispatched_events` references on dev435256 point to no row. The editor does not list such an event (test B1-06). [TEST]
86. **An empty `sys_declarative_action_assignment.specificity` in an update set.** A commit does not compute the field. One row with an empty value empties the action bar of every form of that table: no Save, no button at all. The page shows no error. `syslog` says "formDeclarativeActions - For input string: \"\"". A Table API update of the row repairs it (test UIBT-114). [TEST]
87. **A form action in an update set with no helper rows.** A commit makes no `sys_ux_form_action` row, no layout item and no link row. The button does not show (test UIBT-114). [TEST]
88. **A second import after a UI Builder Save.** The Save makes a new local `update_guid`, even with no edit. A file whose `update_guid_history` names only the last imported version collides at preview (test UIBT-113). [TEST]
89. **A second import whose history names the hand edit.** The commit replaces the whole row. The hand edit is gone, with no warning (test UIBT-113). [TEST]
90. **Two data brokers with one name in one scope.** `sys_ux_data_broker.api_name` has a unique index. The Table API refuses the second row with 403, and the form makes no row (test UIBT-108). [TEST]
91. **A custom relay with no screen mapping, or not in `dispatched_events`.** `api.emit` does nothing and never throws. An unknown name fails with no message. `api.emit` takes the `event_name`, not the API name (test UIBT-110). [TEST]
92. **A `CLIENT_SCRIPT` target whose script row is missing.** The click does nothing and shows no error. Later targets of the same handler still run (test UIBT-107). [TEST]
93. **`${x}` or `{0}` in a `TRANSLATION_LITERAL` message.** Both are placeholders and show as nothing. `${}` and `${x.y}` lose only the `$`. A backslash or a second `$` does not protect the text. Use a `JSON_LITERAL` to show such a text (test UIBT-119). [TEST]
94. **`EXECUTE` on a read transform, or `REFRESH` on a mutating transform in EXPLICIT mode.** Nothing happens, and no error shows. After `EXECUTE`, the output of a mutating transform is only in `event.payload.data.output`, not in a data output binding (test UIBT-111). [TEST]
95. **State inside a formula in the Conditions input of a look-up.** A change of the state does not run the look-up again. A wholly bound condition does (test UIBT-111). [TEST]
96. **A sub-page route with an empty parent, or with a parent sys_id that no row has.** It adds no tab to the viewport `contextual_sidebar`. The route must name the page (test UIBT-117). [TEST]
97. **A page of a page collection with no `sys_ux_app_route.extension_point`.** It does not load. `sys_ux_macroponent.extension_point` alone is not enough (test UIBT-117). [TEST]
98. **A required route field sent under `params`.** On the Workspace App Shell nothing happens: no navigation and no error. Send required fields under `fields` (test UIBT-121). [TEST]
99. **A responsive entry with `min-width`, or with no `reference`.** It never matches. Only `max-width` worked (test UIBT-118). [TEST]
100. **Three Glide Form data resources for one record on one page.** Only the first has output (test UIBT-129). [TEST]
101. **A client script that uses `window`, or that lists `api.data.<id>`.** A client script has no `window`. `Object.keys()` and `JSON.stringify()` return nothing for `api.data.<id>`. Its values come by name only (test UIBT-129). [TEST]
102. **An edit of a shipped page in UI Builder.** One Save customizes two stock records: the page and its `sys_ux_screen` row. The next update of the app skips both, and UI Builder shows no notice (test UPGRADE-TEST, Chapter 16, section 16.9.14). [TEST]
103. **A variant made by "Duplicate".** The copy keeps the `order` of the source, so the two variants tie. The data resources are not copied (test UPGRADE-TEST). [TEST]
104. **A broker or an include with an `api_name` that exists.** The database has a unique index on `sys_ux_data_broker.api_name` and `sys_ux_client_script_include.api_name`. The Table API answers 403. An update set commit drops the row and still says "committed" with 0 preview problems. The error is only in `sys_update_set_log`. A named global application and true Global share the prefix `global.` (test UIBT-116). [TEST]
105. **A full path in `landing_path`.** The platform appends the value to the experience path. The bare URL lands on "Page not found". An empty value gives a blank page (test UIBT-138). [TEST] A Share page of 2023 used the full path, so the rule may have changed over time. [UNSURE]
106. **A `path` with more than 2 parts, or a second registry row for one app config.** Both get HTTP 403 on the Table API (test UIBT-138). [TEST]
107. **`sys_policy` in a Table API body.** A POST with it stores an EMPTY row: every sent field is dropped. A PATCH returns 200 and changes nothing (test UIBT-143). [TEST]
108. **An empty `sys_ux_composite_datasource.sort_by`.** The EVAM page shows no cards and no error (test UIBT-139). [TEST]
109. **A view rule or a form header with no workspace link.** An open view rule (`experience_restricted` = `false`, no `workspace`) acts in every configurable workspace as a fallback. An unlinked header acts in every workspace that has no `headerConfigId`. A test row of this kind acts instance-wide (test UIBT-141). [TEST]
110. **A second form action layout for a table.** Only one layout is used: the highest `specificity`, then the lowest `order`. A new layout with a lower `order` removed every custom button of the first one (test UIBT-126). [TEST]
111. **A token that is not a model field.** On the Form model it arrives as its own text, such as `{{number}}` (test UIBT-127). [TEST]
112. **`gs.setRedirect` in a declarative server script.** It does nothing in the workspace. It leaves a redirect in the session, and the next classic page request follows it once. `action.setRedirectURL` with a URL text gives `NOT_FOUND` and does nothing (test UIBT-127). [TEST]
113. **A keyboard shortcut row with a higher `order` on a stock definition.** It takes the keys of the stock shortcut for every user of the instance. An insert that sends both platforms is refused (test UIBT-151). [TEST]
114. **A `param_payload` with no `{{token}}`.** The row click then does nothing. And `source_component` must be contained in the elementId of the event source (test UIBT-150). [TEST]
115. **`overrides.layout` on a parent with named slots.** The run time wraps all children in one `sn-layout` element, and every slot stays empty. Seen on two custom components on a hand-made page (Share import of 2026-11-28). [TEST] What the builder writes is not tested. [UNSURE]
116. **A row of a table that the target release lacks.** The preview gives a `table_not_found` error. The only answer is "Skip remote update". `sys_ux_lib_component_slot` does not exist on UI Builder 30.1.12 (test UIBT-105). [TEST]
117. **Component drift under an old page.** Removed and added properties are not reported. A mapping to an event row that is now "[Deprecated]" is hidden in the Events tab, with no issue (Share import, Chapter 16, section 16.9.16). [TEST]
118. **A page where no client script lists an include.** `imports` is empty, and the scripts stop with no message (test UIBT-120). [TEST]
119. **A `sys_metadata_delete` row used as a delete.** It deletes nothing. Use a `DELETE` row (test UIBT-131). [TEST]
120. **A theme with no `m2m_app_theme` row.** It imports clean and changes nothing (Share import). [TEST]
121. **A change of `active` on an action assignment that is read at once.** It can take three to five minutes to show (test UIBT-126). [TEST]
122. **`sys_policy` = `read` or `protected` in generated XML.** The row is then read-only for every user, also in Global. The Table API answers HTTP 403 "ACL Exception Update Failed due to security constraints" and cannot clear the value (test UIBW-03). [TEST]
123. **An ACL row with no `active`, `admin_overrides` or `decision_type`.** `active` and `admin_overrides` stay `false`. An empty `decision_type` becomes `allow` some seconds later, also on an ACL meant as `deny` (test UIBT-F2). [TEST] A Fluent `Acl()` call is different: with none of the three fields it builds `active` = `true`, `admin_overrides` = `true` and `decision_type` = `allow` (prompt v1.0 tests T7/C to T9/C). [TEST]
124. **A page whose only route has `parent_macroponent_composition_element_id` = `modalContainerViewport`.** It renders at run time, but UI Builder does not list it. Keep a plain route beside it (test UIBW-10). [TEST]
125. **An empty `sys_ux_screen.macroponent` or `sys_ux_screen.screen_type`.** The Table API accepts it. The page shows "Page not found". The editor says "Can't edit. There is an unknown issue." for an empty `macroponent` (tests UIBW-15 and UIBW-16). [TEST]
126. **A client script that changes a state object in place and sets the same object.** No new render follows. Set a new object or array (test UIBW-19). [TEST]
127. **A flat `styles` map on a node.** The editor stage does not show it, and an edit in the Styles panel drops it (tests UIBT-41 and UIBS-13). [TEST]
128. **A page removed with "Delete page" in UI Builder.** Only the route goes. The screen collection, the screen and the macroponent stay as orphans (test UIBS-15). [TEST]
129. **A renamed landing page.** The page settings change only the route. `sys_ux_app_config.landing_path` keeps the old path, and the experience has no valid landing page (test UIBS-15). [TEST]
130. **A changed URL path of an experience.** In one builder test the ACL `now.<old path>.*` kept its old name (test UIBS-12). The cause is not proven. [UNSURE]
131. **A copy of the builder's `sys_ux_screen_attrs.required_translations`.** The builder writes the text `org.mozilla.javascript.NativeArray@…` there (test UIBS-19). Write `[]`. [TEST]
132. **A Fluent row with an `api_name` that exists on the target.** The install drops the row and says "Installation completed". The only trace is "Duplicate entry ... for key 'api_name'" in `syslog` (test UIBT-226). [TEST]
133. **A Fluent action with no `specificity` in the source.** The field stays empty on the assignment, the form action and the layout (test UIBT-226). [TEST] On the commit path an empty value emptied the action bar (test UIBT-114). The effect on the Fluent path was not looked at. [UNSURE]
134. **A query by `api_name` for an audience or an include that a commit or an install wrote.** It finds no row when the value is only computed. Query by sys_id or by `name` (test UIBT-226). [TEST]
135. **Two registry rows for one path or one app config in a Fluent source.** The install stores both with no message. No rule checks the path, the count or the path depth (test UIBT-226). [TEST] What the URL then opens is not tested. [UNSURE] Two rows with one path in different URL roots are a different case: `/now/<path>` and `/x/<vendor>/<path>` each open their own experience (prompt v1.0 tests, section 18.7.8). [TEST]
136. **A row removed from a Fluent source by mistake.** The next install deletes it from the instance and writes a `sys_metadata_delete` row (test UIBT-226). [TEST]
137. **`sys_policy` in a `Record()` call.** The install stores it as written (test UIBT-226). [TEST]

Items 138 to 147 come from the construct tests of prompt v1.0 on 2026-11-29 (section 18.13.13). [TEST]

138. **An `overrides.layout` with no `version`.** The children of a Container or Custom modal draw at 0x0 pixels. Nothing shows, and no tool, log or console reports it. The editor shows an extra group node per child (tests T4 to T6, `tests/prompt-v1/T4/A/result.md`). [TEST]
139. **`repeatWith` inside `propertyValues`.** The repeater page shows "No content available", and UI Builder shows Data array `null`. Every check before run time is clean (test T3, `tests/prompt-v1/T3/A/result.md`). [TEST]
140. **`flex: 1 1 0px` on items whose parent becomes a column at a breakpoint.** On a phone each item is only its padding high, and its text overflows (test T5, `tests/prompt-v1/T5/A/result.md`). [TEST]
141. **A Fluent `Record()` of `sys_user_role` with a name that exists.** The install drops it with no log line at all, unlike item 132 (test T10/C, `tests/prompt-v1/T10/C/result.md`). [TEST]
142. **An `Acl()` role that is missing on the target.** The install binds the ACL to an existing role of the same name, which can belong to another app (test T10/C). [TEST]
143. **A Fluent `sys_declarative_action_assignment` with no `client_action`.** The build fails with TS2741 (test T8/C, `tests/prompt-v1/T8/C/result.md`). [TEST]
144. **An expression in a Fluent `data` value.** A string joined with `+` fails with TS303. If it is in the first build of the two-build method, no `keys.ts` is made (test T8/C). [TEST]
145. **`--now-unified-nav_header--background-color` on a portal page.** The header does not change. A Portal App Shell page served alone reads `--now-canvas-header-container--background-color` (test T9, `tests/prompt-v1/T9/A/result.md`). [TEST]
146. **A changed row whose payload carries new dates.** The commit overwrites `sys_created_on` of the target row (test T11/A, `tests/prompt-v1/T11/A/result.md`). [TEST]
147. **A record page taken by "Export > XML" and read as an update set.** The file is a plain `<unload>` record file with no `sys_update_xml` row, so a tool that reads update sets finds 0 pages (tests T7/A and T8/A, `tests/prompt-v1/T7/A/result.md`). [TEST]
148. **Code outside `function handler` in a client script.** A helper function declared before `handler` makes the whole script do nothing, with no error; the next target of the same mapping still runs (prompt v1.1 rerun T4/C, `tests/prompt-v1.1/T4/C/result.md`). [TEST]
149. **The route name in the editor URL.** `/now/builder/ui/edit/experience/<registry>/<route name>/<screen>` goes to the experience overview or hangs on "Loading..."; the middle part must be the `sys_ux_app_route` sys_id (all 13 prompt v1.1 reruns). [TEST]

Items 150 to 163 come from the native game of test OPS-1 on 2026-12-24 (section 18.13.16). Most of them give no error message. [TEST]

150. **A responsive value with no `value` key.** A `CLIENT_RESPONSIVE_QUERY` with `default` and `queries` directly beside `type` makes the whole page white. The browser console is empty. The trace is a `NullPointerException` with the name `UxValueTransformers` in `syslog` (Chapter 4, section 4.3.5). [TEST]
151. **One sub-page under two parent pages.** The second parent shows "No content available." (Chapter 4, section 4.14.1). [TEST]
152. **A choice column from `ChoiceColumn()` with no `dropdown`.** Lists, forms and charts show the value, not the label (Chapter 13, section 13.10.5). [TEST]
153. **Attachment rows as `Record()` calls.** The build drops them (Chapter 13, section 13.10.5). [TEST]
154. **Two form action rows with an empty `ui_action` as `Record()` calls.** The build stops with a duplicate error (Chapter 13, section 13.9.2). [TEST]
155. **A `Role` object in a text field of `Record()`.** The field holds `[object Object]` (Chapter 13, section 13.10.1). [TEST]
156. **`api.state` in a timer.** It holds the old value: 720 of 720 cases (Chapter 6, section 6.5.2). [TEST]
157. **A page that the user left.** It keeps running in the shell, and its timers go on. [TEST] `MACROPONENT_READY` does not come again (code read, Chapter 6, section 6.9.2). [PDI]
158. **The shell property `screen` read as "the user came back" on each message.** The shell sends it often with the same `isActive`. A script then opens a second window over the first (Chapter 6, section 6.9.2). [TEST]
159. **The unsaved mark cleared from another component.** The dot on the tab stays (Chapter 6, section 6.11.9). [TEST]
160. **A sub-page in a modal that opens with a plain `MODAL_SELECTED`.** The window says "No content available." The four viewport keys act only through a relay (Chapter 6, section 6.11.4). [TEST]
161. **`gap` and other flex styles in the node `styles` of a Container.** They do nothing. They belong in its layout (Chapter 4). [TEST]
162. **A full local storage in the browser.** Charts show only a title. The console has `QuotaExceededError` (Chapter 7, section on charts). Test PV110-T13 met the same. The page is right, so look at the browser first. [TEST]
163. **A script that only `keyboard_shortcuts` names.** The page takes the key and nothing happens. Another event of the page must name the script too (Chapter 6). [TEST]

Items 164 to 183 come from the tests PONDLIGHT and AD2027 on 2026-12-24 (section 18.13.17). Items 184 and 185 come from the full round of prompt v1.10 on the same day (section 18.13.16).

164. **A component with the `elementId` `root`.** The page stays at "Loading..." and the console is empty (Chapter 4, section 4.4.3). [TEST AD2027]
165. **A later install that should change rows of an own data table.** The rows keep their old values, and only `sys_upgrade_history_log` says so (Chapter 13, section 13.10.5). [TEST AD2027]
166. **`'use strict'` in an include that has `{ imports }` or a default value in its brackets.** The page opens, but the script that needs the include does not run (Chapter 6, section 6.7.3). [TEST PONDLIGHT]
167. **An include of a chain that the client script does not name.** Name every one, not only the first (Chapter 6, section 6.7.4). [TEST PONDLIGHT]
168. **An icon name that does not exist.** An empty place, and a `TypeError` from `nds-bundle` (Chapter 7, section 7.4.6). [TEST AD2027]
169. **`disable_auto_reflow` = `true` on the screen only.** On a phone width the rows inside a modal become columns (Chapter 7, section 7.6.8). [TEST AD2027]
170. **A first css rule in Stylized text that starts with `:host` or `@keyframes`.** It is lost. Start with a `p` rule (Chapter 7, section 7.4.2). [PDI]
171. **A page that hears letter keys, after a press on a button.** The button has the focus, and the space bar presses it. Give the focus back (Chapter 6, section 6.19.11). [TEST PONDLIGHT]
172. **An Audio player that starts with `muted` `false`.** The first mute and unmute sets the volume to 0.5 (Chapter 7, section 7.4.6). [TEST PONDLIGHT]
173. **Header links in the Portal App Shell as the only way to a page.** The header is wider than a phone (Chapter 3, section 3.15). With no links and a logo of 30 px it fitted 360 px. [TEST AD2027]
174. **A dark theme that sets only the general hooks.** Some parts stay light (Chapter 11, section 11.13.6). The round part of a Toggle can be as dark as its track. [TEST AD2027]
175. **A `CrossScopePrivilege()` with another sys_id than the row that the platform made.** The unique index refuses it at each install, and the install says that it is completed (Chapter 13, section 13.10.5). [TEST AD2027]
176. **A new picture under an old theme asset.** The page goes on with the old one. Give the asset a new sys_id (Chapter 11, section 11.13.7). [TEST AD2027]
177. **An Input URL that a script empties after each letter.** It loses the focus (Chapter 6, section 6.19.11). [TEST AD2027]
178. **Two buttons that take turns in one place.** A quick press hits the second one (Chapter 7, section 7.8). [TEST AD2027]
179. **The text "403: You do not have permissions to access this page." read as a missing role.** The sign-in can have ended (Chapter 15, section 15.10.2). Seen in one browser. [TEST AD2027] A signed-in user without the role sees the same text (test PV110-T9). [TEST]
180. **A 500 from `/api/now/uxf/page/hydrate` read as a fault of the page.** Stock experiences give it too (Chapter 2, section 2.19). [TEST AD2027]
181. **`impersonate` in a scoped script.** The function does not exist there (Chapter 15, section 15.13). [TEST AD2027]
182. **A test script in the scope of the app.** It makes rights rows that the app does not need (Chapter 13, section 13.10.5). [TEST AD2027]
183. **`--now-button--tertiary--color` for a Button bare.** It has a hook of its own (Chapter 11, section 11.13.6). [TEST AD2027]
184. **A required Input whose text goes to the state by `NOW_INPUT#VALUE_SET` only.** When the user empties the field, that event does not come, and Save sends the deleted text. `manageInvalid` `true` with `invalid` `false` stops this (Chapter 7, section 7.4.4). [TEST]
185. **One script that closes a Custom modal and changes a state that the modal shows.** The text in the modal keeps the old value until the state changes again. `preserveState` `true` in the request that opens the modal stops this (Chapter 7, section 7.14.5). [TEST]

## 18.12 Open questions

The list is in the order in which answers are needed. Each question names the test that settles it. Test ids that start with `B1-` are in section 18.13.4. Test ids that start with `UIBT-` are in sections 18.13.5 to 18.13.9.

The import tests of 2026-11-27 answered some questions. Each one has the mark **ANSWERED [TEST]** or **PARTLY ANSWERED [TEST]** and a short answer. The numbers stay as they were. Still open after that run: 1, 6, 9, 13, 15, 16, 19, 22 to 24, 27 to 40, 42 to 46. The partly answered questions 5, 10, 14, 17, 20 and 26 each keep an open part.

The UIBT test run of the same evening (section 18.13) answered more questions. That run used UI Builder 30.1.12, and only `admin` opened the pages. Batch F-access of 2026-11-28 added users without the admin role (tests UIBT-07, UIBT-09 and UIBT-27). It also closed the open parts of UIBT-83 and UIBT-11. Batch G-workspace2 of 2026-11-28 answered question 36 and added questions 50 to 54. Batch H-shell-themes of 2026-11-28 answered questions 35 and 50 and added questions 55 to 58. The list after all runs is:

| State | Questions |
|---|---|
| Answered | 2, 3, 4, 6, 7, 8, 9, 10, 11, 12, 16, 18, 19, 20, 21, 22, 25, 26, 27, 29, 30, 31, 33, 34, 35, 36, 37, 38, 39, 41, 42, 43, 45, 46, 48, 49, 50, 51, 52, 59, 61, 69, 70, 74, 75, 76, 79, 83, 93, 95, 98 |
| Partly answered, with an open part | 1, 5, 13, 14, 17, 28, 32, 60, 63, 71, 72, 77, 78, 85, 87, 89, 94, 96 |
| Still open | 15, 23, 24, 40, 44, 47, 53, 54, 55, 56, 57, 58, 62, 64, 65, 66 to 68, 73, 80, 81, 82, 84, 86, 88, 90, 91, 104 to 107 |

The games of 2026-12-24 (section 18.13.16) answered a part of question 63 and added to questions 28, 39 and 52. Test AD2027 (section 18.13.17) answered a part of question 71.

Batches X2-backlog6 and X3-clicks of 2026-11-28 answered questions 59, 61, 69, 70, 83, 95 and 98, and answered a part of questions 60, 78, 87, 94 and 96. They also added to question 2.

The toolbox sweep (test B1-06) and batch J-backlog1 (tests UIBT-100 to UIBT-105) of 2026-11-28 answered questions 6, 19 and 42. They also added to questions 2 and 12. Question 34 moved to "Answered" too: test B1-18 answered it. Batches K-backlog2 and L-backlog3 of 2026-11-28 answered questions 16, 26, 43, 49, 51 and 52. They added to questions 9 and 14. They did not settle question 44. Batch O had answered question 39. The upgrade test and the two batches added questions 66 to 74. The read-only batch M of 2026-11-28 answered a part of question 13 and added to question 2: it read the scripts of the rules of section 18.8. Its answers are [PDI]. Batch N-access2 of 2026-11-28 answered question 20 and the open part of question 31. The second upgrade test answered question 74 and a part of question 72. They added questions 75 to 80. Batches Q-backlog4 and R-backlog5 of 2026-11-28 answered questions 22 and 27 and a part of question 28. They changed question 47: the stale menu could not be reproduced. The Share imports of the same day and the two batches added questions 81 to 91. The table shows the state after all of them.

The numbers changed in this revision. One question left the list, because other chapters answer it. The questions behind it moved up by one. The file `notes/critic-round1.md` still uses the old numbers. Section 18.12.1 gives the map.

**The write path**

1. What does `UxFrameworkScriptables.validateMacroponent` check? The business rule "Macroponent validator" only calls it (section 18.8). Save faulty page rows on a form and collect the `Validation results` messages. Test: B1-05, UIBT-00f. **PARTLY ANSWERED [TEST]** (section 18.8): We tested four faults with one fault for each save. The check reported only a `queries[].queryId` that names no form factor. It reported nothing for a node with no `definition`, a client script `sysId` that no row has, and a duplicate `elementId`. It never stopped the save. `UxFrameworkScriptables` has no `sys_script_include` row, so nobody can read the checks on the instance. [PDI] The full list of checks is still unknown. [UNSURE]
2. Does a commit of an update set run the business rules of section 18.8? Test with a broker row that has no `api_name`. Test: B1-05. **ANSWERED [TEST]** (section 18.2.1): No, at least not for two rules. `api_name` and `unique_name` stayed empty after the commit. Test UIBT-104 tested two more rules, "Enforce unique URL path" and "Update Ux Route ACLs": neither ran. The commit also filled no `required_translations` and applied no dictionary default. A read showed `sys_ux_applicability.api_name`, but the commit did not store it: the field is calculated (test UIBT-226). [TEST] Test UIBT-201 tested "Disallow >1 page registries per UX App" and "Check base url path depth": neither ran. [TEST] The other rules of the 133 are not tested. [UNSURE]
3. Does the order of rows in the file matter at commit? [SHARE] Test: B1-04. **ANSWERED [TEST]** (section 18.2.1): No. A file with child rows before their parents previewed clean and committed.
4. Does the smallest wrapper of section 18.9.5 load and commit? [SHARE] Test: B1-04. **ANSWERED [TEST]** (section 18.2.1): Yes. It loaded, previewed clean, committed and rendered.
5. Are `payload_hash`, `update_guid` and `sys_recorded_at` needed, and must `payload_hash` be correct? What is the formula of `payload_hash`? It is not the Java `String.hashCode` of the payload (section 18.9.5). Test: B1-04. **PARTLY ANSWERED [TEST]** (section 18.2.1): None of the three fields is needed. The platform accepts and keeps a wrong `payload_hash`. The formula is still unknown. It ignores at least `sys_mod_count` and `sys_updated_on`. [UNSURE] Test UIBT-00e adds a limit: "`update_guid` is not needed" holds only for a first import. A second import of a changed row needs `update_guid_history` with the earlier `update_guid` (question 9). [TEST]
6. Does a wrong `display_value` or a wrong `sys_update_xml.type` cause a preview problem? Test: B1-04. **ANSWERED [TEST]** by test UIBT-105 on 2026-11-28: no. Neither causes a preview problem or a commit problem. A wrong `sys_update_xml.name` does: it must be `<table>_<sys_id>` (section 18.9.4).
7. Must the trailing `sys_translated_text` element be there? Test: B1-04. **ANSWERED [TEST]** (section 18.2.1): No.
8. Which empty fields may a row leave out? Older exports lack whole columns. [SHARE] Test: B1-04. **ANSWERED [TEST]** (section 18.2.1): Every empty field element may be left out, for the 8 tables of the test.
9. Does a second import of a changed page under the same sys_id collide? Test: UIBT-00e. **ANSWERED [TEST]** (section 18.9.7): Yes, for a changed row. The preview gives the error "Found a local update that is newer than this one", even with newer dates. With `update_guid_history` = `new:hash,old:hash` the preview is clean and the commit works. Unchanged rows never collide. So a transpiler must keep the `update_guid` of each row that it wrote. **EXTENDED [TEST]** by test UIBT-113: the history must name the `update_guid` of the CURRENT local version. A UI Builder Save makes a new one, even with no edit. The order of the pairs is free. "Accept remote update" works as a way around a missing history.

**The page JSON**

10. Does a hand-made page load, open in UI Builder and run? Test: B1-01 for the smallest page, UIBT-23 for set C. **ANSWERED [TEST]** (sections 18.2.1 and 18.6.3): Yes for the smallest page. It loads, runs and opens in UI Builder with no repair step. Yes for set C too. Test UIBT-23 wrote set C through the Table API. The page runs, and UI Builder opens it with no repair step. Three things stayed untested then: the route ACL pair, access by a user who is not an admin, and set C as an update set file. Test UIBT-23-XML closed two of them. Set C works as an update set file under new sys_ids, with 0 preview problems. The route ACL pair works when it comes in by update set commit. [TEST] Test UIBT-80 proved set C as a Fluent app too. [TEST] The last open part was access by a user who is not an admin. Test UIBT-09 closed it. A user with `canvas_user` opened both set C pages, and a user with no role got "Access Denied" (section 18.7.8). [TEST]
11. Does UI Builder change the JSON on the first Save of an imported page? Which keys does it add? Test: B1-02. **ANSWERED [TEST]** (section 18.2.1): Yes. It sorts the keys. It adds `preset: null` and `align` to the node. It adds `code` to each translation entry. It sets five empty fields to `[]` or `{}`. It inserts one test values row. **REFINED [TEST]** (tests UIBT-20, UIBT-32, UIBT-40, UIBT-41): `preset: null` is added only to a node that was selected in the editor. That node also gets its default property values. A node that nobody selected stays the same. No `align` key was added in these saves. `composition`, `layout` and `required_translations` did not change in the saves of UIBT-40 and UIBT-41. On a Table API insert the platform sorts the keys and adds `code` before any Save.
12. Must a node hold every property of its component, or only the ones that differ from the default? The smallest builder-made node holds four properties (section 18.6.3). [GH] Test: B1-03. **ANSWERED [TEST]** (section 18.2.1): Only the properties that differ from the default are needed. Tested with a Heading only. Test UIBT-32 extends it: a Container and a Button with empty `propertyValues` render and open in the editor. [TEST] So a minimal node is enough for the runtime. But the builder itself does not write a minimal node. It writes every property of the definition with its default: 178 of 184 plain nodes in test B1-06 have the full key set. [TEST] And the editor needs `eventMappings` on every node (test UIBT-102). [TEST]
13. Which table holds the layout template `5832fd4d53c31010e6bcddeeff7b12db`? It is not in `sys_metadata` on the PDI. [PDI] **PARTLY ANSWERED [PDI]** (read-only cases UIBT-135 and UIBT-136): no table holds it. The id is a constant in 6 UI Builder code assets and in the script include `sn_uibtk_api.ComponentBuilderMetadata`. So there is no row to ship. No run was made for this answer.
14. What does the create dialog write for a page that is not "Build responsive"? One real page has `form_factors` = `{}` and a layout with no `queries` (section 18.6.2). [GH] The repository does not say which choice made it. Test: B1-11. **PARTLY ANSWERED [TEST]** (section 18.2.1): The platform treats a layout with no `version` as the old layout form. The page is blank at runtime, and the editor shows "Update layout". What the create dialog writes was not tested. [UNSURE] Test UIBT-42 adds new facts only. `form_factors`, `layout.queries` and `CLIENT_RESPONSIVE_QUERY` switch at 640 px. The breakpoint menu of the editor shows Default (1281 px and up), Medium (1280 px), Custom (640 px, `custom_ff_1`) and Small (500 px). [TEST] **ANSWERED [TEST]** by test B1-11 on 2026-11-28. "Build without responsive" writes `form_factors` = `{}`, `layout.version` = `3.0.0` and no `layout.queries` key. "Build responsive" writes `form_factors` = `{"custom_ff_1":{"max-width":640,"reference":"macroponent"}}`, `layout.version` = `3.1.0` and one `layout.queries` entry. Chapter 7, section 7.6.7, has the full comparison table. Test UIBT-118 measured the standard queries with `form_factors` = `{}`: `now_medium` matches at 1280 px and below, and `now_small` at 500 px and below. With the reflow flags `false` and no `queries`, rows become columns at 640 px and below. [TEST]
15. Is `event.sysId` optional when `event.apiName` is set? Eight real targets have `null`. [SHARE]
16. Is an empty `sys_ux_client_script.type` the same as `default`? [SHARE] **ANSWERED [TEST]** by test UIBT-134: yes. A script with a really empty `type` runs. A Table API POST cannot store the empty value: it becomes `default`. A PATCH can.
17. What do `isHero`, `isNonDestructive`, `isConfiguration`, `offRowStorageId` and `sourceEventCorrelationId` do? Four of them never vary in the page exports. [GH] [SHARE] `isNonDestructive` does vary: it is `true` on eight nodes of the Workspace App Shell: four viewport nodes and four `MACROPONENT` nodes. [PDI] It is `false` on every page node in the exports. Chapter 4, section 4.4, shows the shell nodes. May a page node leave these keys out? The smallest builder-made node has neither `isHero` nor `isNonDestructive`. [GH] Test: B1-03. **PARTLY ANSWERED [TEST]** (section 18.2.1): A page node may leave out `isHero`, `isNonDestructive`, `extensionPoints` and `items`, and more. What the keys do is still open. [UNSURE]
18. Is the `sys_uib_screen_test_values` row needed for the editor to open a page? Test: B1-01 (its file has no such row), B1-14. **ANSWERED [TEST]** (section 18.2.1): No. The editor opens without the row. The first Save makes it, with `macroponent` set and `screen` empty. Confirmed again on UI Builder 30.1.12 (tests UIBT-04, UIBT-20, UIBT-40). The Save makes its row even when a row with `screen` set exists. [TEST] Test B1-14 confirms it again and adds one point. A page with a required URL parameter shows "Missing test values for URL parameters" until a test value is applied. The value goes to the row with `screen` set. [TEST]
19. What is the full catalogue of components, with property names, value forms and events? Test: B1-06. **ANSWERED [TEST]** for this instance by test B1-06 on 2026-11-28. Appendix E is the catalogue: 486 entries, of which the builder wrote 206. It gives the properties with their defaults, the slots and the events of each component on dev435256 with UI Builder 30.1.12. Another instance has other plugins and other rows. Test B1-07 gave the catalogue of handlers (Chapter 6, section 6.11.13). [TEST]

**Variants and routes**

20. Which screen wins when two screens have the same order and no condition? [SHARE] Which wins when both have `order` = `0` and a user fits both audiences? [GH] Test: B1-12. **PARTLY ANSWERED [TEST] at first** (section 18.2.1): With equal order and no condition, the lower `sys_ux_screen.sys_id` was shown. This rests on two samples. Test UIBT-07 tested an audience with two different orders: the lower order is tried first, and a user outside the audience falls through. [TEST] **ANSWERED [TEST]** by test UIBT-109 (section 18.7.9): the lower `sys_ux_screen.sys_id` wins, in 5 of 5 routes. With equal orders and two audiences, the audience of the user decides first. A user in both audiences gets the lower sys_id.
21. Does the lowest order always win? Speakers say so, and the data for the Home page fits. [PDI] Two data sets suggest that a condition ranks above `order` (section 18.7.9). Test: B1-12. **ANSWERED [TEST]** (section 18.2.1): No. A matching condition ranks above `order`. The lowest order wins only inside the conditioned group and inside the unconditioned group. Tests UIBT-06 and UIBT-64 fit this rule. [TEST]
22. Does a `sys_ux_app_config.landing_path` with a full path work? [SHARE] **ANSWERED [TEST]** by test UIBT-138 for UI Builder 30.1.12: no. The value is appended to the experience path as a route, and the bare URL shows "Page not found". A Share page of 2023 has the full path; it rendered at its full URL, and its bare URL was not reported as opened. Whether the form worked in 2023 is not known. [UNSURE]

**Names and scopes**

23. What is the route ACL prefix for an `x_snc_` scope on a current release? The sources disagree (section 18.7.8).
24. What is the URL prefix for vendor prefixes other than `x_` and `sn_`? [TEST]
25. Does an empty `unique_name` on a page property cause harm? The Fluent workspace opened with it. [TEST] Test: B1-05. **ANSWERED [TEST]** (section 18.2.1): No harm seen. The page renders. UI Builder opens the experience and adds nothing. Confirmed again by tests UIBT-50 and UIBT-82. [TEST]
26. Does an empty `api_name` on a broker cause harm? A page binds a broker by sys_id. Test: B1-05. (section 18.2.1): The commit is fine, and nothing fills the field. In that first test no page called the broker. Test UIBT-81 adds one part: a broker with `api_name` set runs on a page. **ANSWERED [TEST]** by test UIBT-108: no harm for a page. A broker with an empty `api_name` runs, and the page gets its output. A call by API name from a script is not tested. [UNSURE]
27. Do two rows with the same `global.<name>` api name collide, one in Global and one in a named global app? **ANSWERED [TEST]** by test UIBT-116: they cannot both exist on `sys_ux_data_broker*` and `sys_ux_client_script_include`. The database has a unique index on `api_name`. The Table API answers 403. An update set commit drops the second row and still says "committed". A Fluent install drops it and still says "Installation completed" (test UIBT-226). Two audiences can show one `api_name`, because their stored columns are empty (section 18.10).
28. Does a `package_private` client script include refuse an import from another scope? Test: UIBT-39. Test UIBT-39 ran the Global case only. **PARTLY ANSWERED [TEST]** by tests UIBT-116 and UIBT-120: no, for `admin`. Imports worked from `x_` to `x_`, `x_` to Global, a named global app to Global and to `x_`, and a store scope to `x_`. A user without the admin role was not tested across scopes. [UNSURE] Inside one scope the imports work for such a user (test OPS-1, Chapter 15, section 15.12). [TEST]
29. Does UI Builder list a named global app apart from Global? Answered: yes. "UIBM Scope Test B GlobalApp" is its own picker entry on dev435256. [PDI] **ANSWERED [TEST]**: test UIBT-03 confirms it. UI Builder shows the named global app as the scope of the experience, and the URL prefix is `/now/`.

**Workspaces, actions and themes**

30. What breaks in a workspace with no dashboard? The shell opened and the home page showed "You don't have any dashboards yet". [TEST] The SDK guide still calls the dashboard mandatory. [SDK] Test: UIBT-55. **ANSWERED [TEST]**: nothing breaks. In test UIBT-50 the home, list and record routes worked with no dashboard. Test UIBT-55 answered the other side. With six kinds of `par_dashboard*` row the home page shows the dashboard. One `par_dashboard_visibility` row for the experience is enough, and the home page needs no literal (section 18.6.5, part 4).
31. Can a user without the admin role open a workspace that has no `ux_route` ACL? [TEST] Test: B1-17, UIBT-09. **ANSWERED [TEST]** (section 18.7.8) for a Global experience: only with a role of the two `ux_route` ACLs named `*`. These roles are `canvas_user`, `delegated_developer`, `sn_app_eng_studio.admin` and `sn_app_eng_studio.user`. A user with no role gets "Access Denied" with HTTP 200. Test UIBT-106 opened a Fluent workspace in an `x_` scope as such users: the same rule holds. [TEST]
32. Which value does `wbApplicabilityConfigId` need: an audience sys_id or the app config sys_id? [GH] [SDK] A platform delete rule treats it as an audience sys_id. [PDI] **PARTLY ANSWERED [TEST]**: the app config sys_id does no harm (test UIBT-50). The other property that `Workspace()` fills this way is `view`. There the value must be a `sys_ui_view.name` (test UIBT-54). Whether an audience sys_id changes anything is open. [UNSURE]
33. What ties `sys_declarative_action_payload_definition.action_key` to a page event? [GH] Chapter 10 keeps the same question open. Test: B1-18. **ANSWERED [TEST]** (test UIBT-57): Nothing. `action_key` ties nothing. The add-on event mapping is the link. With the mapping inactive, or with a wrong `source_element_id`, the button does nothing and logs nothing. Test UIBT-58b confirms it for a List model action: on a page with no mapping the button does nothing. Test B1-18 confirmed it again on a form save: the key `UIBM_S18_ACTION` matched no other value, and the chain worked.
34. When both the layout item and the m2m row give `order` and `variant`, which wins? [PDI] Test: B1-18. **ANSWERED [TEST]** by test B1-18 on 2026-11-28: the link row `sys_ux_m2m_action_layout_item` wins for both. The platform copies the values of the layout item into a new link row once, also over values that the writer sends. Nothing syncs after the insert. A later change of the layout item or of the assignment does not reach the button (section 18.6.6). Not tested: a link row with empty values.
35. Does our own test confirm the merge order of `m2m_theme_style` rows? The documents say that the highest `order` wins, and the stock Vega theme fits. [DOC] [PDI] Test: B1-19. **ANSWERED [TEST]** by test B1-19 on 2026-11-28: yes. Two styles set the same hook, and the style with the higher `m2m_theme_style.order` won, before and after a swap. The styles merge hook by hook (section 18.7.9).
36. Which theme wins when an experience inside the Unified Navigation shell has its own `m2m_app_config_theme` row? What does `m2m_app_config_theme.order` decide? [PDI] Test: B1-19. **ANSWERED [TEST]** for this instance (tests UIBT-62 and UIBT-63): the shell theme wins, by design. The theme request carries `sys_ux_page_registry.parent_app`, and the instance serves the theme of that app. It reads the `m2m_app_config_theme` row only when `parent_app` is empty. This is not a cache effect (section 18.6.7). The part about `order` is now question 50.

**The Fluent target**

37. Can a `Record()` row use a fixed sys_id so that JSON in another row can name it? [GH] Test: UIBT-80. **ANSWERED [TEST]**: Yes. Set C as `Record()` rows with 32-character hexadecimal `Now.ID` keys installs unchanged, runs and opens in UI Builder.
38. Does a page written as `Record()` rows survive `now-sdk transform` in both directions? [SDK] Test: UIBT-83. **ANSWERED [TEST]**: Yes for a change made through the Table API. `transform` brought all four changes back, and a build of the result equals the instance rows. Yes for a real Save in UI Builder too (2026-11-28). The Save needs "Edit in original scope" first. `transform` then changed `composition.json` in place and kept the `Now.include` call. It added `bundles: '[]'`, `event_mappings: '[]'` and the node keys `preset` and `align`. It wrote the new `sys_uib_screen_test_values` row as a `generated/other` file. After the Save the current application of the session was `global`. [PDI] The source after the Save was built and installed again in test UIBT-132. The build gave 53 rows and no delete file. The install changed no row and kept the customer update rows. [TEST]
39. Does XML in a project's `metadata` folder install with the app? Test: UIBT-132. **ANSWERED [TEST]**: Yes. The build copies a file in `metadata/update` into the package with no change. The install writes the row in the application scope (section 18.3.3). Test OPS-1 did the same through the key `metadataDir` of `now.config.json` (Chapter 13, section 13.10.5).

**Found during the checks of this chapter**

40. What is the maximum number of parts in `sys_ux_page_registry.path`? The business rule does not show the number. [PDI]
41. Does an update set commit show the `Validation results` messages of the rule "Macroponent validator"? [PDI] Test: B1-05. **ANSWERED [TEST]** (section 18.2.1): No. Preview and commit showed no message for a page row with broken JSON.

**Found in the late sources**

42. Does UI Builder need `scratchPad.uib.layout` on a node to show its column controls? [GH] Test: B1-03. **ANSWERED [TEST]** by test UIBT-102 on 2026-11-28: yes. Without the key the editor shows a plain Container with grid settings. The runtime does not need the key.
43. How do relay events reach the shell when `sys_ux_screen.event_mappings` is empty and the page maps the event in `internal_event_mappings`? [GH] Test: UIBT-34 with both forms. **PARTLY ANSWERED [TEST]**: an empty `sys_ux_screen.event_mappings` is fine when a target names `sn_canvas_core.NAV_ITEM_SELECTED` directly. The target can be on a component or in `internal_event_mappings` behind a handled event. **ANSWERED [TEST]** by test UIBT-110: `api.emit('NAV_ITEM_SELECTED', payload)` reaches the shell with no event row, no declaration and no mapping. A relay that no screen maps does nothing, with no error.
44. Does the route `list_modal_page` of a copied List page resolve through the platform? The copying app has no such route. [GH] Still open. Test UIBT-117 tried a hand-made Viewport Modal in two forms, and it did not open. [UNSURE]
45. Does the `definition.id` of a deployed custom component equal the md5 value of section 18.3.6? [NPM] Test: B1-20. Answered: yes. The `sys_ux_macroponent.sys_id` of the test component equals the md5 value. [TEST] A hand-made node with that `definition.id` rendered and opened in UI Builder. [TEST]
46. Does the instance record the Table API writes of a component deploy in `sys_update_xml`? [NPM] Test: B1-20. Answered: yes. The deploy left 12 rows in a `Default` update set of the new application. [TEST]

**Found in batch F-access (2026-11-28)**

47. Does a cache flush refresh the Workspaces menu of a running session? Test UIBT-11 showed that a new session lists a new entry. A flush was not tried. Test UIBT-143 could not reproduce the stale menu: a new row showed after one page reload, twice. So a reload was enough in two tests (UIBT-143 and PV110-T7) and not in two others (UIBT-11, and PV110-T7 in round 2). The cause is not known, and `cache.do` was not run. [UNSURE]
48. Does `admin` pass a role audience without the role? **Answered by test UIBT-07.** [TEST] Yes: on UI Builder 30.1.12 on dev435256, `admin` gets the audience variant without the role. Two videos say otherwise. They may describe an older version or a slip (Chapter 15, section 15.6.4).
49. Why did the "Refresh" button of the UIBT-27 page send no request? Its event has three `DATABROKER_OP` `REFRESH` targets on transform data resources. **ANSWERED [TEST]** by test UIBT-111: the question rests on a wrong observation. The click does send a request, `POST /api/now/v1/batch`. The output of broker A is constant, so the page does not change (section 18.6.4).

**Found in batch G-workspace2 (2026-11-28)**

50. What does `m2m_app_config_theme.order` decide among two theme rows of one experience? **ANSWERED [TEST]** by the follow-up of test UIBT-63 on 2026-11-28: the row with the lowest `order` gives the theme. The other row is not used, and the themes do not merge (section 18.7.9).
51. What does `{{sysIds}}` hold when a user selects more than one list row? Test UIBT-58b selected one row. **ANSWERED [TEST]** by test UIBT-125: one string of sys_ids joined by commas with no space, in row order.
52. Does a theme logo import as update set XML with its attachment parts? Test UIBT-63 used the Attachment API. **ANSWERED [TEST]** by test UIBT-107: yes (section 18.6.7). On the Fluent path the same XML form works from the metadata folder of the project (test OPS-1, Chapter 13, section 13.10.5). [TEST]
53. Why is a Workspace App Shell experience with an empty `parent_app` still served inside the Unified Navigation frame? Test UIBT-63 saw it. [UNSURE]
54. Does `sys_ux_composite_datasource.sort_by` set the order of EVAM cards? Test UIBT-65 did not check the order. [UNSURE]

**Found in batch H-shell-themes (2026-11-28)**

55. Does `glide.ui.polaris.theme.custom` apply a theme when `m2m_app_theme` has no rows? The documents say yes. The test needs a delete of the stock rows, so it did not run. [UNSURE]
56. Does a new login read a theme preference row that the Table API wrote? In test UIBT-61 the running session did not read it. [UNSURE]
57. How does an audience on `m2m_app_theme`, `m2m_theme_style` or `m2m_app_config_theme` change the result? Batch H set no audience. [UNSURE]
58. Does the Theme tab of Preferences go away with exactly one published theme and no variant? A video says so. Batch H had four published themes. [UNSURE]

**Found in the interactive sweeps (2026-11-28)**

59. Where does the builder store "Open in new tab" of the handler "Open page or URL"? The tick box was on for an external URL, and no payload key showed it (test B1-07). **ANSWERED [TEST]** by test UIBS-41: unticked writes `external.target` = `"_self"`; ticked writes no `target` key.
60. What does an `INTERACTION` target do at runtime? Test B1-07 read the target and did not run it. **PARTLY ANSWERED [TEST]** by test UIBT-204: the runtime loads the interaction from a registry by `interaction.sysId`, and the next target still runs. For a test interaction the load failed; for "DEMO Create new record" the click called `/api/now/uxf/databroker/exec`, but nothing visible opened. What a working interaction shows is open. [UNSURE]
61. What does the "Screen is dirty" tick box write? Test B1-07 added "Screen Status Changed" with defaults only. **ANSWERED [TEST]** by test UIBS-41: `isDirty: true`; the other 14 keys stay `null`.
62. What name does the builder give a property script at a custom breakpoint? Test B1-13 covered the default breakpoint only. [UNSURE]
63. What `items[]` entry does a page collection tab get from the builder, and how are data driven tabs made? Test B1-15 did not reach either. **PARTLY ANSWERED [TEST]**: test UIBS-16 saw what the builder writes for a page collection tab (Chapter 7, section 7.13). In test OPS-1, tabs from a page collection, fixed tabs and tabs from a repeater all ran on one hand-written page. How `dynamicTabData` is filled is still not known. [UNSURE]
64. What does the row of `sys_uib_screen_test_values` with `macroponent` set hold? It was `{}` on 7 pages (test B1-14). [UNSURE]
65. Do the pages of the sweeps run? No sweep ran check R. The rules of the sweeps say what the builder writes. [UNSURE]

**Found in batches K-backlog2 and L-backlog3 and in the upgrade test (2026-11-28)**

66. What writes the `_2` ending of a data broker `api_name`? It is not the business rule, the Table API, the form or a commit (test UIBT-108). [UNSURE]
67. Why does one refresh go to `/api/now/uxf/databroker/exec` and another to `/api/now/v1/batch`? Test UIBT-111 saw both. [UNSURE]
68. What do `stopPropagation` on an event mapping and `deferred` on a data entry do? Test UIBT-134 found no effect. [UNSURE]
69. What is the unit of `cachePolicy.ttl`? `CACHE_ONLY` works, and the unit was not measured (test UIBT-134). **ANSWERED [TEST]** by test UIBT-208: milliseconds. 1000 is about 1 s, 5000 about 5 s, 300000 about 300 s. The cache survives a page reload. One odd result with `ttl` 5 stays open. [UNSURE]
70. Does a route with an empty or missing parent show in the viewport `modalContainerViewport`? Test UIBT-117 tested `contextual_sidebar` only. **ANSWERED [TEST]** by test UIBT-205: no. The route must name the page that holds the viewport, as for `contextual_sidebar`.
71. Which of the three auto reflow flags makes rows into columns at 640 px? Test UIBT-118 did not split them. **PARTLY ANSWERED [TEST AD2027]** at 390 px: with `true` on the screen and `false` on the macroponent, the rows of the page stay rows, but rows and grids inside a Custom modal become columns. With `true` on both, they stay too. The node layout key alone was not tested. [UNSURE]
72. What does the upgrade log show when the vendor also changed a customized record? The first upgrade test met only "skipped and not different" rows (Chapter 16, section 16.9.14). **PARTLY ANSWERED [TEST]** by test UPGRADE-TEST2 (Chapter 16, section 16.9.15): for two `sys_ux_client_script` rows the log shows `disposition` 4, `changed` true, `resolution_status` `not_reviewed` and the list "Skipped Changes to Review". A PAGE that is skipped and different was not reached: the pages that the vendor changed were read-only. [UNSURE]
73. Does the next update see a record as customized again after "Revert to Base System"? The revert left a second `sys_update_xml` row. [UNSURE]
74. Do preset values that the page does not override follow an update of the app that owns the preset? The storage makes it likely (Chapter 16, section 16.9.4). **ANSWERED [TEST]** by test UPGRADE-TEST2: yes, at the storage level and in UI Builder. The update changed 6 shipped presets, and UI Builder showed the new value on a page whose own row did not change. Overridden values stayed. Not opened at run time; no page overrode a value that the vendor changed (Chapter 16, section 16.9.15).

**Found in batch N-access2 and in the second upgrade test (2026-11-28)**

75. Which call carries the access decision for a refused page? Tests UIBT-106 and UIBT-112 did not find it. **ANSWERED [TEST]** by test UIBT-200: no API call carries it. The HTML document of `GET /now/<path>/<route>` carries it. Its key `forwardedRoutes` maps the refused route to `custom403`, and every call is HTTP 200. The same document holds an early data request for the real page (`forOffDocumentEvaluation`), so the data resources run for a refused user. A user with no table access gets no rows. A refused user cannot run a transform data broker whose `execute` ACL needs a role that the user lacks (403). The route ACL gives the data no protection of its own (Chapter 15, section 15.4.11).
76. Does a scripted route ACL (`advanced` = true) follow the same name rule? **ANSWERED [TEST]** by test UIBT-207: yes. The role row and the script are joined with AND. A script with no `answer =` counts by the value of its last expression. A script-only ACL opened its route for a user without `canvas_user` (Chapter 15, section 15.4.11). Not tested: `admin` on a scripted ACL with `admin_overrides` = false. [UNSURE]
77. Does a scripted `sys_ux_screen_condition` row work for a variant inside a viewport? How does `sys_ux_screen.screen_condition` mix with audiences and ties? Test UIBT-109 tested top-level variants with no `screen_condition`. **ANSWERED [TEST]** for the mix by test UIBT-206: the five-step rule of section 18.7.9. **PARTLY ANSWERED [TEST]** for the scripted rows: inside a viewport the Table API accepts them, and they changed nothing when the nested page was opened by URL. A viewport loaded by a handler or by tabs was not tested. [UNSURE]
78. Does a raw role name in `sys_ux_applicability.roles` work? Do `sys_ux_list.roles` and `sys_ux_list.groups` filter a list? Do field ACLs cut the data of a GraphQL data broker? Tests UIBT-115 and UIBT-128 did not reach these. **PARTLY ANSWERED [TEST]** by test UIBT-201: an update set commit stores a raw role name in `roles` as written, also a name that no role has. The runtime match for a user without admin, `sys_ux_list` and field ACLs are open (test UIBT-208 did not run its field ACL part). [UNSURE]
79. What do the `auth_routes` keys `custom404`, `custom403` and `login` do? They swapped no page on the Workspace App Shell (test UIBT-142). A portal shell, a route permission on a dashboard viewport route and a public page with data resources are not tested. **ANSWERED [TEST]** by test UIBT-207. On the Portal App Shell each key names a route of the same experience: the page for an unknown URL, the page for a refused route and the landing route of a guest. `auth_routes` works on the Portal App Shell only. `sys_ux_route_permission` rows are the share list for route records under "Dashboard viewport", not page access; an empty `read` row means nobody. On a public page the table ACLs and the data broker ACLs hold for a guest; an `execute` ACL with no role gives a guest 403. The document of a public page names every other route of the experience (Chapter 15, sections 15.8.1, 15.10.2 and 15.10.3).
80. What does the "Resolve Conflicts" form show for a page that the customer and the vendor both changed? Why did one update write two `application` history rows for one app? (Chapter 16, section 16.9.15) [UNSURE]
81. Why did a commit store `sys_security_acl.decision_type` = `allow` and `sys_app.license_model` = `none`, which the payloads lack? ANSWERED [TEST] for `decision_type` (test UIBT-F2): the commit applies no default. The script action "Update ACL default decision_type" sets `allow` about 10 seconds after the load (section 18.8.1). `sys_app.license_model` was not looked into. [UNSURE] On a Fluent install the build always writes `license_model` = `none` into the `sys_app` file, so the case does not exist there (test UIBT-226). [TEST] `decision_type` read `allow` one minute after a Fluent install with no element. The cause there is not split. [UNSURE]
82. Does an old event mapping to a "[Deprecated]" event row still fire at run time? What does a UI Builder Save do to a mapping that the Events tab hides? (Chapter 16, section 16.9.16) [UNSURE]
83. Does the builder write `overrides.layout` for a parent with named slots? On a hand-made page it emptied the slots of two custom components. Stock components with named slots were not tested. **ANSWERED [TEST]** by test UIBS-40: no. For named-slot parents, custom and stock, the builder writes `overrides.composition` only, with `slot:"<name>"` on each child, and every child sat in its slot at runtime. It writes `overrides.layout` only for a default-slot parent.
84. What do `sys_ux_app_config.default_route_type` and `prefetch_limits` do? Both are stored and sent to the client, and showed no effect (test UIBT-138). [UNSURE]
85. Do `access` = `package_private` and `private` = `true` gate a user without the admin role? Every cross-scope result of test UIBT-120 is for `admin`. **PARTLY ANSWERED [TEST]** by test UIBT-200: for a user with `canvas_user` the cross-scope pages open, and their data brokers run, also the `private` one. The buttons that call the includes were not clicked. [UNSURE]
86. How does the platform pick the stock link rows of a new `sys_ux_form_action_layout`? It took 5 of 13 `global` items and 3 of 21 `incident` items (test UIBT-126). Which of two add-on event mappings for one action wins? [UNSURE]
87. Can an update set XML with `<sys_policy>read</sys_policy>` make a custom page read-only? ANSWERED [TEST] by test UIBW-03: yes, for the Table API and the classic form. The commit stores `read`. A later Table API write gets HTTP 403. The row was not opened in UI Builder. Open: how to remove the value. Still open: do "Disallow >1 page registries per UX App" and "Check base url path depth" run on a commit? [UNSURE] **PARTLY ANSWERED [TEST]** by test UIBT-201: neither rule runs on a commit. A custom page with `read` shows no read-only banner in UI Builder. A second commit with an empty `sys_policy` does not remove the value. How to remove it is still open. [UNSURE]
88. Where does the platform store a tracked event? `sys_uxa_event` stayed at 0 rows after test UIBT-144. [UNSURE]
89. Which keys make a `custom` row of `sys_polaris_utility_menu_config` show? `icon` and `uri` were not enough. How does a customer menu get its first item, when the Table API insert of `sys_polaris_configurable_menu_item` fails with 403? (test UIBT-151) [UNSURE] The `glide.login.home` part is **ANSWERED [TEST]**: the property sets the page after login and the target of `/`. A URL that the same browser asked for as a guest, the user preference `my_home_navigation_page` and a homepage destination rule win over it. The platform wraps any value (Chapter 11, section 11.7.1).
90. Which shell property keys act? No effect was seen for `fuzzyCount` = `{"default":5}`, `ws_navigation_mode` = `breadcrumb`, an audience in `wbApplicabilityConfigId` (as `admin`), `notificationsEnabled`, `currentScreenLinkConfiguration` and `contextualConfigurationItems` (portal shell). `maxActivePageCount`, `timeLeftWarning` and `sys_ux_page_property.route` were not tested (test UIBT-137). [UNSURE]
91. How does the relay field `sys_ux_macroponent.da_relay_models` name its event? What does "Upgrade Group" on a layout group do? Does a list action that is not experience restricted show in Core UI? What does `sys_scope_delete` hold? (tests UIBT-126, UIBT-127 and UIBT-131) [UNSURE]
92. Why did a change of the experience URL path in UI Builder not rename the ACL `now.<old path>.*` (test UIBS-12)? The rule "Update Ux Route ACLs" renamed a route-level ACL after a Table API `PATCH` of `sys_ux_app_route.route_type` (test UIBT-104). The two cases change different fields on different tables. That may be the cause; it is not tested. [UNSURE]
93. What does an ACL with no role row do for a user without the admin role? An empty Roles field in Create > Experience still makes the ACL. On one of three ACLs the platform set `advanced` = `true` with a logged-in script; on two it did not (test UIBS-11). **ANSWERED [TEST]** by test UIBT-200: a logged-in user with no role passed the route check on four such experiences. The scripted `isLoggedIn()` ACL lets every logged-in user in. A guest goes to the login page (Chapter 15, section 15.3.1). Why only one ACL became scripted is still not known. [UNSURE]
94. How can a customer remove `sys_policy` = `read` from a row that a commit made read-only? **ANSWERED [TEST]** for the second commit by test UIBT-201: a second commit with an empty `sys_policy` updates the other fields and leaves `read`. No way to remove the value is known. The custom page shows no read-only banner in UI Builder. [UNSURE]
95. Which route does the runtime use for a modal open when a page has a plain route and a `modalContainerViewport` route (test UIBW-10)? **ANSWERED [TEST]** by test UIBT-205: the modal uses the route that names the page and the element id; the URL uses the plain route.
96. What is the stored word of the cache policy "Network"? What is the runtime effect of `renderStrategy` = `priority` and of `data[].headers` (test UIBS-19)? **PARTLY ANSWERED [TEST]** by test UIBS-41: the word is `NETWORK_ONLY`, stored with `delay`, not `ttl`. The runtime effects are not tested. [UNSURE]
97. Does a `GlideAjax` call from a Global client script reach a scoped script include on a workspace form? The same-scope case works with and without the prefix (test UIBW-20). [UNSURE]
98. Does an emoji survive a Save in UI Builder? The Table API path, the editor stage and the runtime are fine (test UIBW-09). **ANSWERED [TEST]** by test UIBS-41: yes. A Heading label typed with emoji and an accent kept every character through a UI Builder Save, and the runtime showed it.
99. The click cases that did not run: UIBS-07 (data resource sweep; sweep X3-clicks ran it later, PARTIAL), UIBS-18 (named global application; needs a change of the session application and a second user), UIBS-24 (two editors; needs two users) and UIBS-26 (UI interaction builder; the Diagram Builder data rows are missing on dev435256). [UNSURE] An update of four store apps and a "Repair Application" of `sn_ui_int_modals` did not load the 36 missing records. So UIBS-26 cannot run on dev435256 (Chapter 10, section 10.5.6). [PDI]
100. What does a Fluent install do in the cells that test UIBT-226 left open? ANSWERED [TEST] for the stored rows (section 18.8.1): defaults are applied, no rule runs, a duplicate stored `api_name` drops the row. Open, because no browser ran: which registry row takes a shared path; what a 4-part path and a second registry do at run time; whether a page finds an audience or an include by a computed `api_name`; whether the include with `sys_policy` = `read` is read-only in a form and in UI Builder; whether the action works without payload rows on this path. [UNSURE]
101. What sets `sys_security_acl.decision_type` = `allow` after a Fluent install: the install default or the script action? A read within 5 seconds of an install would split them (test UIBT-226). [UNSURE]
102. Does a second `sys_ux_applicability` row clash when both rows have a stored `api_name`? The dictionary says `unique` = `true`; only rows with an empty stored column were tested (test UIBT-226). [UNSURE]
103. Does an install remove a `sys_declarative_action_group` row when the source drops it? The table has no `sys_metadata` row (test UIBT-226). [UNSURE]

The second-backlog batches of the evening of 2026-11-28 answered questions 75, 76, 79 and 93, and parts of 77, 85 and 89 (tests UIBT-200, UIBT-206, UIBT-207 and UIBT-151). [TEST] The table above counts them. The questions behind this note are new.

**Found in batches X1-access3, X4-components, Y1 and Y2 (2026-11-28 evening)**

104. Does `admin` pass a scripted route ACL with `admin_overrides` = false? Test UIBT-207 did not run it. [UNSURE]
105. Why does the app creator refuse a non-admin user in a REST session? Does it check `isScopeAdmin`? Test UIBT-156 did not run these parts (Chapter 12, section 12.7.19). [UNSURE]
106. Does an uninstall and a new install of `sn_ui_int_modals`, or a support case, load the 36 missing Diagram Builder records? Neither was tried. An update and a "Repair Application" did not load them (Chapter 10, section 10.5.6). [UNSURE]
107. Does `glide.login.home` work with a `now/...` value that has no leading slash? Which wins: the user preference `my_home_navigation_page` or a homepage destination rule? Test UIBT-151 got no result for the first and did not test the second (Chapter 11, section 11.7.1). [UNSURE]

### 18.12.1 Old and new question numbers

| Old number | New number | Note |
|---|---|---|
| 1 to 17 | 1 to 17 | Unchanged. Question 17 has new wording: `isNonDestructive` does vary. |
| 18 | removed | Answered. The bundle definition `69785d8f4725211030576848946d43e3` is the `sys_ux_macroponent` row "Record List". Its `category` is `bundle` and its scope is `sn_now_list_common`. [PDI] See Chapter 4, section 4.12, and Chapter 7, section 7.3. |
| 19 to 42 | 18 to 41 | Each number is one lower. |
| none | 42 to 46 | New in this revision. |

Two old questions have a part of their answer now. Old question 36 (now 35) called the theme style order unproven. Chapter 11 cites the documents for it, so this chapter states the rule in section 18.7.9. Test B1-19 proved the rule on 2026-11-28. [TEST] Old question 31 (now 30) asked whether a workspace needs a dashboard. Our Fluent test shows that the shell opens with none. [TEST] Test UIBT-55 shows the home page with a dashboard. [TEST]

## 18.13 Proposed test plan

**Results of the test runs of 2026-11-27 and 2026-11-28.** We ran five batches on dev435256 on the evening of 2026-11-27. A sixth batch, F-access, ran on 2026-11-28 from about 02:20 to 03:00 Denver time. A seventh batch, G-workspace2, ran on 2026-11-28 from about 02:40 to 03:00 Denver time. An eighth batch, H-shell-themes, ran on 2026-11-28 from about 14:24 to 14:32 Denver time. It ran tests UIBT-60 and UIBT-61 in full and test B1-19. All tests ran on UI Builder 30.1.12 (`sn_ui_builder`), with the toolkit apps (`sn_uibtk*`) at 30.1.3. The instance was updated from UI Builder 30.0.31 on 2026-11-27, before the run. Tests B1-01 to B1-05, B1-12, UIBT-00f and the first run of UIBT-23 ran earlier, on 30.0.31. In the five batches of 2026-11-27 only the user `admin` opened the pages. Batch F-access opened pages as test users by impersonation. [TEST] In batch G-workspace2 only `admin` opened the pages. The table shows the counts after batch G-workspace2.

| Batch | Tests | Run | Pass | Partial | Fail | Not run |
|---|---|---|---|---|---|---|
| A: experience | UIBT-01, 03, 04, 05, 06, 07, 09, 10 to 14, 00e, 23-XML | 14 | 14 | 0 | 0 | none |
| B: editor 1 | UIBT-20, 22, 24, 25, 26, 28 to 32 | 10 | 10 | 0 | 0 | none |
| C: editor 2 | UIBT-27, UIBT-33 to UIBT-44 | 13 | 13 | 0 | 0 | none |
| D: workspace | UIBT-50 to UIBT-65, UIBT-58b | 17 | 16 | 0 | 1 (UIBT-62) | none |
| E: Fluent | UIBT-80 to UIBT-83 | 4 | 4 | 0 | 0 | none |
| Total | | 58 | 57 | 0 | 1 | 0 |

Notes on the counts:

- UIBT-29 passed with one finding on `LEN`. UIBT-41 passed at runtime and is partial in the editor. UIBT-39 passed for the Global case only. UIBT-64 passed after a change of the parent page.
- UIBT-07, UIBT-09 and UIBT-27 ran in batch F-access on 2026-11-28. All three are PASS. The table counts them in their first batches.
- UIBT-83 and UIBT-11 moved from PARTIAL to PASS in batch F-access. UIBT-83 got its real Save in UI Builder. UIBT-11 got its recheck in a new session.
- Before batch F-access the totals were 51 run, 46 pass, 4 partial, 1 fail and 6 not run.
- UIBT-55, UIBT-63, UIBT-65 and the new test UIBT-58b ran in batch G-workspace2 on 2026-11-28. All four are PASS. The table counts them in batch D.
- UIBT-63 passed after two changes to its plan. UIBT-62 stays FAIL at R for the tested case. Its cause is now known (section 18.6.7).
- Before batch G-workspace2 the totals were 54 run, 51 pass, 2 partial, 1 fail and 3 not run.
- UIBT-60 and UIBT-61 moved from PARTIAL to PASS in batch H-shell-themes on 2026-11-28. The owner allowed a change of the shell look for that run. Both themes were applied at runtime, and the shell was then set back to Coral. The table counts both tests in batch D.
- Before batch H-shell-themes the totals were 58 run, 55 pass, 2 partial, 1 fail and 0 not run.
- Test B1-19 (theme merge) also ran in batch H-shell-themes and is PASS. It is a batch 1 test, so the table does not count it.
- Every UIBT test of the plan now has a run, or a batch 1 test covers it. Some tests have parts that did not run; their rows say which. Of the builder sweeps B1-06 to B1-19, twelve now have a result in this chapter: B1-06 to B1-11, B1-13 to B1-16, B1-18 and B1-19. Section 18.13.4 has the results of the interactive sweeps of 2026-11-28. All four sweeps, S1 to S4, now have a result.
- Batch J-backlog1 ran six backlog tests on 2026-11-28, from about 14:25 to 15:15 Denver time: UIBT-100 to UIBT-105. Five are PASS. UIBT-105 is PARTIAL: one third-party file was loaded and previewed, and it was not committed, by rule. The table above does not count these six tests. Section 18.13.12 has their results.
- With batch J the totals are 64 run, 62 pass, 1 partial and 1 fail.
- Batch O-fluent2 ran four backlog tests on 2026-11-28, from 15:17 to 15:36 Denver time: UIBT-132, UIBT-133, UIBT-153 and UIBT-154. UIBT-133 and UIBT-153 are PASS. UIBT-132 and UIBT-154 are PARTIAL. The table above does not count these four tests. Section 18.13.12 has their results.
- With batch O the totals are 68 run, 64 pass, 3 partial and 1 fail.
- Batch K-backlog2 ran seven backlog tests on 2026-11-28, from about 15:10 to 16:05 Denver time: UIBT-107, 108, 110, 111, 113, 114 and 119. All seven are PASS. UIBT-114 has one harmful finding: an empty `specificity` emptied the action bar of incident forms for about two minutes (section 18.6.6). The table above does not count these tests. Section 18.13.12 has their results.
- With batch K the totals are 75 run, 71 pass, 3 partial and 1 fail.
- Batch L-backlog3 ran nine backlog tests on 2026-11-28, from about 15:20 to 16:00 Denver time: UIBT-117, 118, 121, 122, 123, 124, 125, 129 and 134. Six are PASS. UIBT-117, UIBT-122 and UIBT-134 are PARTIAL. The table above does not count these tests. Section 18.13.12 has their results.
- With batch L the totals were 84 run, 77 pass, 6 partial and 1 fail.
- Batch N-access2 ran six backlog tests on 2026-11-28, from about 16:00 to 18:00 Denver time: UIBT-106, 109, 112, 115, 128 and 142. All six are PASS. In UIBT-142 the part about `auth_routes` is settled only partly. The test users were real logins in a browser, with no impersonation. The table above does not count these tests. Section 18.13.12 has their results.
- **With batch N the totals are 90 run, 83 pass, 6 partial and 1 fail.**
- So 32 of the 59 record-write cases of the backlog have run: 6 in batch J, 4 in batch O, 7 in batch K, 9 in batch L and 6 in batch N. Together they settled 126 backlog items in full and 48 in part, and 5 extra points. Batch K settled 21 items in full and 6 in part. Batch L settled 28 in full and 16 in part, and 2 extra points. 4 items of batch L stay open. Batch N settled 31 items in full and 12 in part. 1 item of batch N stays open.
- The upgrade test UPGRADE-TEST ran on 2026-11-28 too. It is not a UIBT case, so the totals do not count it. It has four parts: three PASS and one PARTIAL (Chapter 16, section 16.9.14).
- The second upgrade test UPGRADE-TEST2 ran on 2026-11-28, from about 16:08 to 16:35 Denver time. The totals do not count it either. It has seven points: six PASS and one new fact. It did not reach a page that is "skipped and different" (Chapter 16, section 16.9.15).
- **The read-only cases are counted apart from the write tests.** Batch M-readonly ran seven read-only backlog cases on 2026-11-28: UIBT-135, 136, 148, 149, 145, 130 and 146. Four are PASS as read-only cases and three are PARTIAL. They wrote nothing and ran nothing in a browser. So the totals of 90 run, 83 pass, 6 partial and 1 fail do not include them. Their answers carry the tag [PDI], not [TEST]. Section 18.13.12 has their results.
- With batches M and N, 39 of the 59 backlog cases have a result: 32 write tests and 7 read-only cases. The 7 read-only cases looked at 119 open points: 64 settled yes, 43 partly and 12 no.
- Batch Q-backlog4 ran five backlog tests on 2026-11-28, from about 16:45 to 17:30 Denver time: UIBT-116, 120, 126, 127 and 131. Four are PASS. UIBT-127 is PARTIAL. UIBT-126 is PASS with two parts not run. The table above does not count these tests. Section 18.13.12 has their results.
- With batch Q the totals were 95 run, 87 pass, 7 partial and 1 fail.
- Batch R-backlog5 ran eight backlog tests on 2026-11-28, from about 16:40 to 17:20 Denver time: UIBT-137, 138, 139, 141, 143, 144, 150 and 151. UIBT-138, UIBT-141 and UIBT-144 are PASS. UIBT-137, UIBT-139 and UIBT-150 are "PASS in part", and UIBT-143 and UIBT-151 are PARTIAL. The totals count all five as partial. UIBT-140 was skipped: test B1-19 settled it. The table above does not count these tests.
- With batch R the totals were 103 run, 90 pass, 12 partial and 1 fail.
- UIBT-105 moved from PARTIAL to PASS on 2026-11-28 in batch "P-share". The owner allowed commits of Share update sets on dev435256 on that day. The Share Drawer file committed after three skips (Chapter 16, section 16.4.12).
- **With batches Q and R and UIBT-105 the totals are 103 run, 91 pass, 11 partial and 1 fail.**
- So 45 of the 59 record-write cases of the backlog have run: 6 in batch J, 4 in batch O, 7 in batch K, 9 in batch L, 6 in batch N, 5 in batch Q and 8 in batch R. With the 7 read-only cases of batch M, 52 of the 59 cases have a result. Seven remain: UIBT-140 (skipped, settled by test B1-19), UIBT-147, UIBT-152 and the four custom component cases UIBT-155 to UIBT-158.
- Batch Q settled 31 backlog items in full and 11 in part. 2 stay open, and 2 were skipped because other tests had settled them. Batch R settled 15 open points in full and 18 in part. 11 stay open. Together the write batches J, O, K, L, N, Q and R settled 172 items in full and 77 in part.
- Batch "P-share" committed four Share update sets as a learning exercise on 2026-11-28. It is not a UIBT case, so the totals do not count it. All four files committed. Three work in full, and one is stored and has no effect (Chapter 16, section 16.4.12).
- Batch S-web-tests ran 17 tests on 2026-11-28, from about 17:20 to 18:00 Denver time: 14 tests proposed from the web search (UIBW-03, 08, 09, 10, 11, 13, 15 to 22) and three follow-ups (UIBT-F1, UIBT-F2, UIBT-F3). 16 are PASS and UIBW-13 is PARTIAL. UIBW-11 and UIBW-20 are PASS with one part open each. UIBW-21 and UIBW-22 are read-only cases in the browser. UIBW-12 and UIBW-14 did not run. These are not backlog cases, so the totals of 103 run, 91 pass, 11 partial and 1 fail do not count them. Section 18.13.12 has their results. They settled 11 open points in full and 6 in part.
- The click sweeps T1 and T2 ran on 2026-11-28: cases UIBS-04 to UIBS-28 of the backlog. Section 18.13.4 has the status of each case. Sweep T1 (UIBS-04 to UIBS-15, about 16:28 to 17:45 Denver time) settled 20 open points in full and 14 in part. Sweep T2 (UIBS-16 to UIBS-28, 17:26 to 18:12 Denver time) covered 110 open points: 48 settled in full, 22 in part and 40 not. Sweep T2 ended early. The totals do not count the click cases.
- Batch W-fluent3 ran one case of the second backlog on 2026-11-28, from 19:00 to 19:07 Denver time: UIBT-226. It is PASS for the Fluent column of section 18.8.1, by reads only (letters F and Q). No browser ran, so the letters R, B, S, I and N did not run. It made five installs of one Fluent app with now-sdk 4.14.3. It settled 17 open points in full and 1 in part. The table above does not count this test. Section 18.13.12 has its result.
- **With batch W the totals are 104 run, 92 pass, 11 partial and 1 fail.** UIBT-226 is not one of the 59 cases of the first backlog, so "52 of 59" stays.
- Batch X1-access3 ran three cases of the second backlog on 2026-11-28, from about 19:15 to 20:00 Denver time: UIBT-200, UIBT-206 and UIBT-207. UIBT-206 and UIBT-207 are PASS. UIBT-200 is PARTIAL: the buttons that call the cross-scope includes were not clicked. The test users were real logins in a browser. Chapter 15, sections 15.4.11, 15.6.8, 15.8.1 and 15.10, has the results.
- Batch X4-components ran four custom component cases on 2026-11-28, from about 19:15 to 21:00 Denver time: UIBT-155, UIBT-156, UIBT-157 and the web test UIBW-12. UIBT-155, UIBT-156 and UIBT-157 are PARTIAL. UIBT-157 was read-only. UIBW-12 is PASS; it is a web test, so the totals do not count it. UIBT-158 did not run: no time was left. Chapter 12, sections 12.5.8 and 12.7.19, has the results.
- Batch Y2-login-home ran the open item of UIBT-151 on 2026-11-28, from 19:40 to 19:51 Denver time: the `glide.login.home` test. That item is PASS and done. The status of UIBT-151 stays PARTIAL, because the menu and utility items are as before. So the totals do not change for it (Chapter 11, section 11.7.1).
- Batch Y1 updated four store apps for the UI interaction builder (`tests/uibt/INTERACTION-FIX`). It is not a UIBT case, so the totals do not count it. The builder still cannot draw its canvas on dev435256 (Chapter 10, section 10.5.6).
- **With batches X1 and X4 the totals are 110 run, 94 pass, 15 partial and 1 fail.** UIBT-200, UIBT-206 and UIBT-207 are second-backlog cases, like UIBT-226. UIBT-155, UIBT-156 and UIBT-157 are first-backlog cases. So 55 of the 59 cases of the first backlog have a result. Four remain: UIBT-140 (skipped, settled by test B1-19), UIBT-147, UIBT-152 and UIBT-158.
- Batch X2-backlog6 ran four cases of the second backlog on 2026-11-28, from about 19:19 to 21:00 Denver time: UIBT-201, UIBT-202, UIBT-204 and UIBT-205. UIBT-201, UIBT-204 and UIBT-205 are PASS. In UIBT-201 the raw role name is settled only partly, and in UIBT-204 the `INTERACTION` target is settled only partly. UIBT-202 is PARTLY: "Reapply Changes", a "Save Merge" with no field change and the duplicate with add-on event mappings ran; "Reviewed and Retained" on the form and the plain value "Reviewed" did not. Chapter 16, sections 16.4.11, 16.8.3, 16.9.3 and 16.9.18, and chapter 3, sections 3.4 and 3.8, have the results.
- With batch X2 the totals are 114 run, 97 pass, 16 partial and 1 fail.
- Batch X3-clicks ran on 2026-11-28 in the evening. It had one write test of the second backlog, UIBT-208, and three click cases, UIBS-07, UIBS-40 and UIBS-41. UIBT-208 is PARTIAL as a write test: the Create Record output and the unit of `ttl` ran; the call of a broker by API name and the field ACL part did not. The click cases are counted apart, as for sweeps T1 and T2: UIBS-07 PARTIAL (31 data resources written), UIBS-40 PASS, UIBS-41 PARTIAL. Chapter 5, sections 5.6, 5.7 and 5.8, chapter 4, sections 4.4.6 and 4.6.6, and chapter 7, sections 7.3.4 and 7.11.4, have the results.
- **With batches X2 and X3 the totals are 115 run, 97 pass, 17 partial and 1 fail.** UIBT-201, 202, 204, 205 and 208 are second-backlog cases, like UIBT-226. So "55 of 59" for the first backlog stays.

What the run did not do:

- **Check I** (update set import) ran only for UIBT-00e and UIBT-23-XML. All other rows went in through the Table API or a Fluent install.
- **Check F** ran only for UIBT-01 and UIBT-04. **Check S** ran for UIBT-04, 20, 32, 40 and 41.
- **Users without the admin role** opened five experiences in batch F: "UIBM Gen C", "UIBM T23X", "UIBM T09", "UIBM T07" and "UIBM T27". Batch N-access2 added more: three `x_` scope experiences, two workspaces, and the seven experiences of the batch. No such user opened any other test page. The Table API tests created no route ACL pair, so UI Builder shows "Roles: No roles found" for those experiences. Those pages fall under the two `*` ACLs (section 18.7.8).
- The second scope of UIBT-39 did not run. The real UI Builder Save for UIBT-83 ran on 2026-11-28.
- Check B (open in UI Builder) did not run for UIBT-07, UIBT-09 and UIBT-27. Check I did not run for UIBT-07.
- Batch G-workspace2 ran no check I and no check F. The logo of UIBT-63 went in through the Attachment API, not as XML parts.
- Batch H-shell-themes ran no check I and no check F. Every check ran as `admin`. No theme row had an audience. The property `glide.ui.polaris.theme.custom` was not tested with an empty `m2m_app_theme` table.
- The interactive sweeps S2-handlers and S3-layout ran no check R, no check I and no check F. Their results say what the builder writes. The sweep S4-settings (B1-16, UIBS-03, B1-18) ran runtime checks for the side navigation, the header search and the action button only. It ran no check I and no check F. The sweep S1-toolbox (B1-06) ran no check R, no check I and no check F. It shows what the builder writes for each toolbox entry. It did not render the 12 pages.
- Batch J-backlog1 ran no check F. Only `admin` opened the pages. Check B ran for UIBT-100 to UIBT-103 only. Check S ran for UIBT-101 and for one page of UIBT-102.
- Batch O-fluent2 ran no check I, no check F and no check S. Only `admin` opened the pages. No page of the batch was opened in the UI Builder editor. A change of an installed row on a classic form did not run. The React part of UIBT-154 did not run.
- Batch K-backlog2 ran no check F. Only `admin` opened the pages. Its imports did not use the form buttons: the files went to `/sys_upload.do`, and preview and commit ran through the Ajax calls of the two buttons. The records are the same as with the buttons.
- Batch L-backlog3 ran no check I, no check S and no check F. Only `admin` opened the pages. It ran no impersonation, so the value of `session.user.isImpersonating` during impersonation was not read. The hand-made Viewport Modal of UIBT-117 did not open.
- Batch N-access2 ran no check F. Check B ran read-only on three experiences, and nothing was saved. Check S did not run. Not done: the scripted route ACL form, conditions inside a viewport, a raw role name in `sys_ux_applicability.roles`, `sys_ux_list.roles`, field ACLs with a GraphQL data broker, `auth_routes` on a portal shell, and a public page with data resources.
- Batch Q-backlog4 ran no check S and no check F. Check B ran only for UIBT-116, on the experience overview, with no Save. Every result is for `admin`. Not done: the route ACL of a case B experience for a user without admin, `package_private` and `private` for such a user, "Upgrade Group" on a layout group, two add-on event mappings for one action, the relay field `da_relay_models` at run time, a list action in Core UI, and an app publish with a `sys_metadata_link` row.
- Batch R-backlog5 ran no check I and no check F. Every write was a Table API call, and every result is for `admin`. Not done: `glide.login.home` (it needed a go-ahead; batch Y2 ran it later), `cache.do`, every check as a user without admin, `maxActivePageCount` and `timeLeftWarning`, `sys_ux_page_property.route`, list configuration ties and ribbon settings, the read-only check in UI Builder (it needs an update set XML with `sys_policy`), a working inbox, `featureRoutes`, and `custom_element_name` or `lit_widget` on a utility row.
- Batch "P-share" ran no back-out, no check S and no check F. No card was moved on the Kanban page, and no Save was pressed in UI Builder. The theme was not linked to the shell. No second release was used.
- Batch M-readonly ran reads only (letter Q). It ran no check R, B, S, I, F or N. The test scripts of UIBT-145 and the test actions of UIBT-146 were not written. UIBT-130 made no export through the UI.
- Batch S-web-tests ran as `admin` only, with no impersonation. It ran check I for one file (the update set of UIBT-F2 and UIBW-03). Not done: UIBW-12 and UIBW-14, a Save in UI Builder with an emoji, an open modeless dialog, Update and Delete on an existing record of the custom table, the cross-scope `GlideAjax` case, the UI Builder banner on the UIBM policy row, and `sys_app.license_model`.
- Sweep T1 ran no runtime check (check R), no check I and no check F. Its results say what UI Builder 30.1.12 writes. Most dialog buttons were clicked by a small in-page script that calls `.click()`; typing, pickers and Save bars were real input. Not done: the `x_` scope runs (they need a change of the session application), "Update layout", and all of UIBS-07.
- Sweep T2 ran runtime checks only where its rows say so: the tab label of a collection page, the user actions of UIBS-22 and the dashboards of UIBS-21 and UIBS-28. Every action ran as `admin`, so "for that user only" was not checked with a second user. No ATF step was run. The sweep ended early at 18:12 Denver time: a helper's mistaken click in the user menu logged the shared admin session out.
- Batch W-fluent3 ran no check R, B, S, I or N. The Chrome session was signed out, so every result is a read with `now-sdk query`. The update set column and the Table API column were not written again. A row changed on the instance and then installed again was not run (test UIBT-132 covers it).
- Batch X1-access3 ran no check I and no check F. Every write was a Table API call. Not done: `admin` on a scripted route ACL with `admin_overrides` = false, the include buttons of the UIBT-120 pages as a user without admin, a viewport loaded by a handler or by tabs, groups in a `sys_ux_route_permission` row, and a page rendered through the "Dashboard viewport" component.
- Batch X2-backlog6 ran check I for UIBT-201 only (five update set files), and no check F. Every result is for `admin`, with no impersonation. Not done: a Save in UI Builder on the page with `sys_policy` = `read`, the runtime match of a raw role name for a user without admin, "Reviewed and Retained" set on the upgrade form, the plain value "Reviewed", a merge with a changed value in the code editor, editing one of two handlers with one id, and a working UI interaction.
- Batch X3-clicks ran no check I and no check F. Every action ran as `admin`. The click cases say what UI Builder 30.1.12 writes; they ran runtime checks only where their rows say so (slots and repeaters of UIBS-40, the heading and the look-up start of UIBS-41). UIBT-208 was written by Table API. Not done: the call of a broker with an empty `api_name` by name, field ACLs on a GraphQL broker, a hard reload for the cache, an input bound by clicks, the Client Information proxy and 17 of the 30 small values of UIBS-41.
- Batch X4-components ran no check I and no check S. Check B ran read-only, with nothing saved. Not done: `develop`, `now-cli` without `snc`, a move with the `Default` update set, the `shortcuts` key, lifecycle actions and slot children on a page. The `snc` tool ran, because the batch order asked for it, although `tests/uibt/BRIEF.md` says not to run it.

The detail of each test is in `tests/uibt/<TEST-ID>/result.md`. The batch summaries are the files `notes/instance/uibt-results-*.md`. The list of corrections is `notes/instance/uibt-corrections-2026-11-27.md`. The tables in sections 18.13.5 to 18.13.9 give the status of each test.

### 18.13.1 The loop

![The test loop for one generated case](../diagrams/ch18-test-loop.svg)

Each test follows the same steps on the PDI. No other instance is ever a target.

1. Generate the XML with fresh sys_ids. Name each record with the test number, for example "UIBT03 Home".
2. Check the file offline. Every sys_id inside the JSON must be a row in the file or a platform id of section 18.5. Every JSON field must parse.
3. Load the file in **Retrieved Update Sets**. Preview it. Commit it.
4. Query the rows.
5. Open the experience in UI Builder.
6. Open the runtime URL.
7. Save the page in UI Builder. Query the rows again. One speaker had to save a hand-copied page again in UI Builder before its styling was right. [VID sU6qnKndb0o 8:22] So run step 6 before and after this step.
8. Write the result to the test index.

### 18.13.2 Verification methods

| Code | Method | Passes when |
|---|---|---|
| I | Import: load, preview, commit | The preview lists no problem. The commit log has no error. |
| Q | Query rows with `now-sdk query <table> -a pdi` | Every generated row exists. Every field equals the generated value. Compare JSON fields as parsed JSON, not as text. |
| B | Open `/now/builder/ui/experience/<registry sys_id>` | The experience and its pages load with no error message. The content tree shows every element. The data, script and event panels show the generated items. |
| R | Open the runtime URL | The page renders. The stated action gives the stated result. |
| S | Save in UI Builder, then repeat Q | The rows still hold the generated content. Record every difference: each one is a rule for the prompt. |
| F | Compare with a fixture | The generated rows equal the rows that UI Builder wrote for the same step, apart from ids and dates. |
| N | Negative test | The stated failure happens. |

Six aids help with B and R.

- **Developer > Open page definition** opens the page record from the editor. [VID QjHOqdHRybk 29:30] On dev435256 the path is **Open related records > Open page definition**. [PDI]
- The Inspector lists resolved property values, element ids and duplicate ids. [VID 06CGO3sGKBI 7:34]
- The Versions related list of a `sys_ux_macroponent` row lets a tester restore a page after a bad write. [VID mxQ0GZDhIWA 40:55]
- The list filter "Composition contains <sys_id>" on `sys_ux_macroponent` finds every page that names a script, a component or a data resource. [VID nJF6zyjL0M0 40:00]
- The table `sys_client_interaction` records page loads. A speaker reads the screen route and the variant id of each load there. [VID gvdBt-_rSbU 7:14] The table exists on the PDI with the label "Client Interaction". [PDI]
- A form save of the page row runs the rule "Macroponent validator". Its messages list what the platform check found (section 18.8). [PDI] Test UIBT-00f tested four faults. The check reported only the missing form factor. It gave no message for the three `composition` faults, and it never stopped the save. [TEST]

The test run on UI Builder 30.1.12 adds four notes to these checks. [TEST]

- **Check Q.** A Table API insert or update stores every JSON field of `sys_ux_macroponent` again with sorted keys and an indent of four spaces. It does the same for `sys_ux_screen.event_mappings`. So a text compare fails for a correct row.
- **Check B.** The editor URL of one variant is `/now/builder/ui/edit/experience/<sys_ux_page_registry sys_id>/<sys_ux_app_route sys_id>/<sys_ux_screen sys_id>`. Opening a generated page wrote nothing, on more than 35 pages. A sub-page in a headless viewport needs the suffix `/params/is-headless-viewport/true/parent-screen-id/<parent screen sys_id>/parent-element-id/viewport_1`. Without it, UI Builder opens the experience overview (prompt v1.2 test T6, Chapter 4). [TEST]
- **Check S.** Save is disabled on a page that was only opened. So "Save with no change" needs one step first. Select a component, or delete a component and press Undo. Then Save is enabled. Selecting a node is already an edit of that node: the Save adds its default property values and `preset: null`.
- **Check B, read-only.** The prompt v1.0 tests of 2026-11-29 opened every page by the editor URL above, with the UI Builder application picker on Global. A page of another scope opens read-only with "Different application scope ... Edit in original scope". So check B needs no application switch. `/now/builder/ui/experience/<sys_ux_app_config sys_id>` stays blank: use the registry sys_id. A workspace record page needs 40 to 90 seconds on its first open (Chapter 14, section 14.8.2).
- **Check S on another scope.** The page is read-only until "Edit in original scope", which can change the current application of the session. The prompt v1.0 tests did not run S on the Fluent path for this reason. The banner on a Fluent page varies. [TEST] In the prompt v1.2 rerun most Fluent pages showed "Different application scope ... Edit in original scope" (tests T5/C, T6/C, T7/C, T8/C and T12/C). In prompt v1.2 test T4 the banner said "Private application scope ... can't be edited", with no "Edit in original scope" link, although `sys_scope.private` was false for that app (`tests/prompt-v1.2/T4/C2/result.md`). In test T10/C, in one session, the default variant showed "Private application scope ... can't be edited", and the next variant showed "Different application scope" with "Edit in original scope" (`tests/prompt-v1.2/T10/C/result.md`). In test PV110-T1 all three Fluent pages showed "Different application scope"; in v1.9 one of them had shown "Private application scope". The cause is not known. [UNSURE] Check B still works, because the page opens read-only. In the prompt v1.6 rerun (2026-11-30) the same T1/C page showed "Private application scope ... can't be edited" about 1 minute after the install, and "Different application scope ... Edit in original scope" about 10 minutes later at the same URL (`tests/prompt-v1.6/results-T1-T2-T11.md`). [TEST] So the banner can change with time after an install; the cause is still [UNSURE].
- **Check S, after the Save.** The editor can keep a "Leave site?" guard for about 10 minutes after a Save, although Save is disabled again (prompt v1.0 test T9, Chapter 16, section 16.10.1).
- **Check N by impersonation.** `POST /api/now/ui/impersonate/<user sys_id>` with test users that have no password works for route ACL and variant checks. A first sign-in shows a "Work your way" tour dialog over the page (Chapter 15, section 15.4.13).
- **Check S.** UI Builder 30.1.12 has an issues badge next to Preview. One example is the error "Buttons need at least one event to work." An issue does not stop a Save. Dismissing an issue card counts as an edit.

Batch K adds a warning for check R. [TEST]

- **Do not prove a refresh with the resource timing list.** `performance.getEntriesByType('resource')` missed several data calls in test UIBT-111. An older result, "the Refresh button of UIBT-27 sent no request", was wrong for this reason.
- **Prove a refresh with a changing output.** Use a data broker that returns a new value on each run, for example the server time. Or wrap `window.fetch` and read the answer.
- **Look for the right URL.** Several data calls of one click go out as one `POST /api/now/v1/batch`. A single call can go to `/api/now/uxf/databroker/exec`.
- **Count events with client state.** Test UIBT-111 mapped each data resource event to a script that adds 1 to a state counter. The counter is the proof, not the console.

Order and conditions of variants apply only on the real URL, not in the UI Builder preview. [VID foQ2zFjDTQI 21:29] So variant tests need method R.

One speaker reports that the Automated Test Framework had no steps for UI Builder pages at that time. [VID GfCCcR7gVoI 45:10] So the plan uses record reads and a browser.

### 18.13.3 Mapping to the feature catalogue

Chapter 17 holds the feature catalogue in three parts. Each row has an id. The id prefix names the area.

| Chapter | Id prefixes | Area |
|---|---|---|
| 17a | `F-HOME`, `F-EXP`, `F-SET`, `F-PAGE`, `F-VAR`, `F-SUB`, `F-PRV`, `F-SAVE` | The builder home, experiences, settings, pages, variants, sub-pages, preview and save |
| 17b | `F-EDT` | The editor: components, styles, data, scripts and events |
| 17c | `F-WSP` | Workspaces, actions, lists, forms and theming |

A test covers a catalogue row when two things are true. The generated rows hold the records that the row names. And the check that the row names passes.

The first batch (section 18.13.4) carries its catalogue ids. The phase tables after it name each feature in words. Write the catalogue ids into the test index when a phase test is built (section 18.13.11). One catalogue feature can have rows in two catalogue files. Chapter 17 will keep one row and make the other a pointer. Use the id of the row that stays.

### 18.13.4 Batch 1: the 20 follow-up tests

The completeness check of this book proposed 20 tests on the PDI. They are the first batch, because they close the most open points for the least work. The order is by value for the transpiler.

Tests B1-01 to B1-05 are import tests. They are the write path of the transpiler. Tests B1-06 to B1-16 are builder sweeps. In a builder sweep a person does a step in UI Builder, and we read the rows that the builder wrote. Those rows become fixtures (section 18.4). Tests B1-17 to B1-20 need access to more than one user or tool.

The column "Closes" gives the question numbers of section 18.12. The column "State" is the state on 2026-11-27.

**Results of the interactive sweeps of 2026-11-28.** Two sweeps ran in Chrome on dev435256, with UI Builder 30.1.12 and the user `admin`, from about 14:20 to 14:55 Denver time. [TEST] A person made the content with clicks in the editor and pressed Save. Then we read the rows. No runtime check ran. So each result says what the builder writes, not what the runtime does. The sweep S2-handlers used the experience "UIBM S07 Handlers" (`uibm-s07`). The sweep S3-layout used the experience "UIBM S10 Layout" (`uibm-s10`). The summaries are `notes/instance/sweep-results-S2-handlers.md` and `notes/instance/sweep-results-S3-layout.md`.

| Test | Sweep | Status | One-line result |
|---|---|---|---|
| B1-06 | S1-toolbox | PASS | 196 of 196 toolbox entries and 10 of 10 layouts added, saved and read. 0 skipped, 0 failed. 9 node keys on 153 of 197 single nodes. Every definition property written with its default. 280 of 473 toolbox rows are hidden. The catalogue is Appendix E. |
| B1-07 | S2-handlers | PASS in part | 30 handlers read on one Button. A target has 10 keys. A shell event gets a relay row, a target and a screen mapping. |
| B1-08 | S2-handlers | PASS | 8 of 8 overlay kinds read. No overlay field exists. The modeless dialog is a bundle with five `DATABROKER_OP` handlers. |
| B1-09 | S2-handlers | PASS | The Utility panel and the Dock are root Containers with the node key `hoistedContent`. |
| B1-10 | S3-layout | DONE | An override is a `propertyValues` key. `bundles[].instanceId` is `_1`, `_2`. Removing a preset writes all properties as literals. |
| B1-11 | S3-layout | DONE | "Build responsive" writes `custom_ff_1`, layout `3.1.0` and one query. "Build without responsive" writes `{}` and layout `3.0.0`. |
| B1-13 | S2-handlers | PASS | A property script gets `scriptSysId` and a row. A payload script gets `inlineScript`. The row is deleted with the component. |
| B1-14 | S3-layout | DONE, one finding | URL parameter test values go to the row with `screen` set. The Hide component test value is not stored. |
| B1-15 | S3-layout | PARTIAL | Viewport, sub-pages, page collection and three tab kinds read. A page collection tab and data driven tabs were not done. |
| B1-16 | S4-settings | PASS | 5 of 5 steps. Create > Experience writes the route ACL and no page property. `chrome_toolbar` gets `type` = `json`. Every settings Save deletes and inserts the `m2m_app_config_theme` row when its `theme` is empty. Follow-up test UIBT-F1: a row that holds a theme is not touched. No app shell field after Create. |
| UIBS-03 | S4-settings | PASS for two pages | Required parameters go to `fields`, optional ones to `optional_parameters`, each also to `props`. The page Type is a `sys_uib_search_facet_item_m2m_element` row. No page ACL. Three of five Type values and a template page were not done. |
| B1-18 | S4-settings | PARTIAL | The chain was made on platform forms and works at runtime. The link row wins for `order` and `variant`. UI Builder has no control for the add-on event mapping. An empty payload mapping was not validly tested. |

The sweep S4-settings ran on the same day, with the experience "UIBM S16 Settings" (`uibm-s16`). [TEST] The builder made that experience with Create > Experience. The summary is `notes/instance/sweep-results-S4-settings.md`. Test UIBS-03 is a case of the backlog in section 18.13.12.

The sweep S1-toolbox (test B1-06) ran on the same day, from about 14:20 to 15:15 Denver time, with the experience "UIBM S06 Toolbox" (`uibm-s06`, 12 pages). [TEST] The first add was made with real mouse clicks. A script made the other adds with clicks on the editor's own buttons. The editor code wrote every node. The summary is `notes/instance/sweep-results-S1-toolbox.md`. So all four sweeps now have a result.

| Test | What to do | What to read | Catalogue ids | Closes | State |
|---|---|---|---|---|---|
| B1-01 | Import a hand-made smallest set as update set XML: experience, app config, route, screen collection, screen and one page with one Heading. Preview, commit, open the runtime URL, open it in UI Builder. | The preview problems. Whether the page renders. Whether the editor opens it. | F-EXP-001, F-EXP-016, F-PAGE-007, F-VAR-001, F-EDT-198 | 10, 18 | **Ran. Passed.** 0 preview problems. The page renders and opens in the editor. [TEST] |
| B1-02 | Open the page of B1-01 in UI Builder. Change nothing and press Save. Then change one label and save again. | The difference in `sys_ux_macroponent.composition`, `.layout`, `.data` and in `sys_ux_screen.event_mappings`, before and after. | F-SAVE-001, F-SAVE-003 | 11 | **Ran.** The differences are in section 18.2.1. [TEST] |
| B1-03 | Import the same page three times with fewer keys each time. First: no `scratchPad`, `isHero`, `isNonDestructive`, `extensionPoints` or `items`. Second: only the `label` property. Third: only `elementId`, `definition` and one property. | Which form renders and opens in the editor. | F-EDT-198; Chapter 17b, section 17b.24, point 15 | 12, 17, 42 | **Ran**, with nine more layout variants. All node forms render when the layout has `version`. `scratchPad` was not tested, so 42 stays open. [TEST] |
| B1-04 | Vary the XML wrapper: a wrong `payload_hash`, no `update_guid`, no trailing `sys_translated_text`, rows in another order, no empty columns, the small wrapper. | The preview result and the commit result for each form. | none; this is the write path. Nearest row: F-SAVE-004 | 3, 4, 5, 6, 7, 8 | **Ran.** All seven forms import and render. A wrong `display_value` and a wrong `type` were not tested, so 6 stays open. [TEST] |
| B1-05 | Commit a set with a transform data broker that has no `api_name`, a page property with no `unique_name`, and a page with broken JSON in `composition`. Then open the page row on a form and save it. | Whether the business rules fill the fields on commit. Whether the "Macroponent validator" messages show. | F-EDT-296, F-SET-029 | 1, 2, 25, 26, 41 | **Ran in part.** The commit filled nothing and showed no message. The form save was not made in this run. Test UIBT-00f made it later (section 18.8). No page called the broker. [TEST] |
| B1-06 | Toolbox sweep: add every toolbox component once to a test page with default settings. Save. Read the nodes. | `definition.id`, the default `propertyValues` keys and the event names for each component. | F-EDT-045, F-EDT-188 to F-EDT-259 | 19 | **Ran** on 2026-11-28 (sweep S1-toolbox). **PASS.** All 196 toolbox entries and the 10 layouts were added and read. The result is the catalogue in Appendix E. Not done: runtime rendering, the Events tab by eye for each component, the mandatory mark by eye. [TEST] |
| B1-07 | Handler sweep: on one Button, add each standard handler once. | The `eventMappings` target JSON for each handler. | F-EDT-354 to F-EDT-362 | none here; Chapter 17b, section 17b.24, points 5 and 6 | **Ran on 2026-11-28. PASS in part.** 30 of about 43 list entries were added and read; all 23 standard entries are done. A builder-made target has 10 keys. Shell events use a relay row, `dispatched_events` and a screen mapping. `INTERACTION` is a fourth target type. No runtime check. Result: Chapter 6, section 6.11.13. [TEST] |
| B1-08 | Overlay sweep: add alert, confirm, confirm and destroy, iframe, viewport and custom modals, a popover and a modeless dialog. | `definition.id`, the property keys, the field that holds overlays, the event names. | F-EDT-171 to F-EDT-187 | none here; section 17b.24, points 7 and 8 | **Ran on 2026-11-28. PASS.** All 8 overlay kinds were added and read. No overlay field exists: each overlay is a root node. A handler names a modal with `[component-id$='<elementId>']`. The modeless dialog is a bundle with a repeater, a conditional and a controller. No runtime check. Result: Chapter 7, section 7.14.8. [TEST] |
| B1-09 | Add one component to the Utility panel root and one to the Dock root. | Which field and which key hold them. | F-EDT-036, F-EDT-037 | none here; section 17b.24, point 1 | **Ran on 2026-11-28. PASS.** Field `composition`. Each root is a root Container with the key `hoistedContent`. The node is not in the layout items. `sys_ux_screen.macroponent_config` gets `__hasUtilityPanel`. No runtime check. Result: Chapter 7, section 7.5.1. [TEST] |
| B1-10 | Presets and bundles: add a Form with the record preset. Override one property. Disable one preset event mapping. Reset. Remove the preset. Unbind one part of a Record list bundle. | The node keys `preset`, `overrides` and `bundleLink`, and `sys_ux_macroponent.bundles`, after each step. | F-EDT-133 to F-EDT-139 | none here; section 17b.24, point 2 | **Ran on 2026-11-28. DONE** (8 steps). An override is a key in `propertyValues`; the node key `overrides` is not used. A disabled event goes to `preset.disabledEventTargetIds`. "Reapply preset value" removes the key. "Remove current preset" writes all properties as literals. The editor has no "Reset component" and no unbind action. Not done: enabling the event again. Result: Chapter 8, section 8.5.10. [TEST] |
| B1-11 | Responsive: create one page with "Build responsive" and one without. On the first, add a custom breakpoint. Then set a property, a style and Hide component for one breakpoint. | `form_factors`, `layout.queries`, the `CLIENT_RESPONSIVE_QUERY` form, the script name `<elementId>/<queryId>/<property>`, and which width `now_medium` and `now_small` mean. | F-PAGE-012, F-PAGE-013, F-EDT-012 to F-EDT-014, F-EDT-092, F-EDT-418 | 14 | **Ran on 2026-11-28. DONE.** Question 14 is answered. "Build responsive" writes `custom_ff_1` (640), layout `3.1.0` and one query. "Build without responsive" writes `{}` and layout `3.0.0`. `now_medium` is 1280px and below. `now_small` is 500px and below. A literal value at a breakpoint makes no script, so the script name `<elementId>/<queryId>/<property>` did not appear. Not done: runtime at each width. Result: Chapter 7, section 7.6.7. [TEST] |
| B1-12 | Variant choice: two variants that both fit, with orders 0 and 10. Then swap the orders. Then make them equal. Then one variant with no condition at a low order against one with a condition at a high order. Then delete the default variant. | Which variant the runtime URL shows in each case. | F-VAR-007, F-VAR-008, F-VAR-026 | 20, 21 | **Ran in part**, as generated sets with conditions on a route field. Results in section 18.7.9. Audiences and the deleted default variant were not tested. [TEST] |
| B1-13 | Scripted values: add a scripted property, a formula and a script for a handler payload. Then delete the component. | When the builder writes `inlineScript` and when `scriptSysId`. Whether the `sys_ux_client_script` row stays with no owner. | F-EDT-120, F-EDT-121 | none here; section 17b.24, points 11 and 12 | **Ran on 2026-11-28. PASS.** A property script gets `scriptSysId` and a `sys_ux_client_script` row of the type `transform`, named `<elementId>/now_default/<property>`. A payload script gets `inlineScript`. A formula is a `CLIENT_TRANSFORM`. The builder deletes the script row with the component. Not done: a custom breakpoint. Result: Chapter 6, section 6.11.13. [TEST] |
| B1-14 | Test values: set a test value for a URL parameter and for Hide component. Then delete the `sys_uib_screen_test_values` row and open the page again. | `sys_uib_screen_test_values.macroponent_config`. Whether the editor needs the row. | F-PRV-001 to F-PRV-006 | 18 | **Ran on 2026-11-28. DONE, with one finding.** The row with `screen` set holds the URL parameter values as a flat map. The row with `macroponent` set stays `{}`. The Hide component test value is not stored. With the row deleted, the editor opens and shows "Missing test values for URL parameters". Question 18 is confirmed again. Result: Chapter 3, section 3.16. [TEST] |
| B1-15 | Viewport, sub-pages and tabs: add a viewport with two sub-pages and one page collection. Add repeater tabs, related list tabs and data-driven tabs. | Whether `extension_point` is set on `sys_ux_macroponent`, on `sys_ux_app_route`, or on both. The `items[]` of each tab type. | F-EDT-163 to F-EDT-167, F-SUB-001 to F-SUB-012 | none here; section 17b.24, point 9 | **Ran on 2026-11-28. PARTIAL** (9 of 12 steps). `extension_point` is set on `sys_ux_macroponent` and on `sys_ux_app_route`, only for a page of a page collection. A static tab is `local`; a repeater tab and a related list tab are `template`. Not done: a page collection as a tab, data driven tabs, the Record Tabs component, runtime checks. Result: Chapter 7, sections 7.12.6 and 7.13.4. [TEST] |
| B1-16 | Experience settings in the builder: add one side navigation item. Turn notifications and global search on. Set one alert option. Try to change the app shell of the saved experience. | `sys_ux_page_property.type` of `chrome_toolbar` (`json` or `string`). The other property rows. Whether the app shell field locks. | F-SET-022 to F-SET-027, F-WSP-025, F-EXP-012 | none here; it settles the wording of item 9 in section 18.11 | **Ran on 2026-11-28. PASS** (5 of 5 steps, sweep S4-settings). `chrome_toolbar` gets `type` = `json`, and the side navigation showed at once. The first settings Save creates `alert_auto_dismiss_config` (`type` = `string`, JSON text), `auto_expand_now_alert_message` and `globalSearchDataConfigId`. Notifications and global search are keys of `chrome_header`. Every settings Save deletes the `m2m_app_config_theme` row and inserts one with an empty `theme`. The settings page has no app shell field. Not tried: a change of the app shell on the platform form. Result: Chapter 3, section 3.15, and Chapter 9, section 9.3.1. [TEST] |
| B1-17 | Access: open the Fluent workspace, which has no `ux_route` ACL, as a test user without the admin role. Create an experience in UI Builder with the named global app selected. Preview while impersonating. | Who gets in. The ACL name and the URL for a named global app. Whether UI Builder lists that app apart from Global. Whose session Preview uses. | F-EXP-015, F-WSP-002, F-HOME-021, F-PRV-010 | 29, 31 | Not started as written. Test UIBT-03 answered question 29. Test UIBT-09 answered question 31 for a Global experience. [TEST] The Preview part and the named global app part are open. |
| B1-18 | Declarative action chain: create one form action of the type UXF Client Action with a payload. Add it to a form action layout. Give the layout item and the m2m row a different `order` and `variant`. Map the action to a page event with a `sys_ux_addon_event_mapping` row. | What ties `action_key` to the page event. Which `order` and `variant` win. Whether the mapping is active after the save. | F-WSP-250 | 33, 34 | **Ran on 2026-11-28. PARTIAL** (sweep S4-settings). The chain was made on the platform forms and works at runtime. Question 34 is answered: the link row wins for `order` and `variant`, and nothing syncs after the insert. Question 33 is confirmed. The mapping was active at the next page load, with no cache flush. UI Builder 30.1.12 has no control that maps a declarative action to a page event, so the mapping was made on the form of `sys_ux_addon_event_mapping`. No new handled event was made. A mapping with an empty payload JSON was not validly tested. Result: Chapter 10, section 10.12.11. [TEST] |
| B1-19 | Theme merge: one custom theme with two styles that set the same style value, at orders 0 and 100. Then swap the orders. Then give one experience inside the Unified Navigation shell its own `m2m_app_config_theme` row. | Which value the browser shows. Which theme the experience uses. | F-WSP-317, F-WSP-325, F-SET-021 | 35, 36 | **PASS** (Q, R; 2026-11-28, batch H-shell-themes). The highest `m2m_theme_style.order` wins for the same hook, before and after the swap. The styles merge hook by hook. An experience inside the shell still gets the theme of the parent app, also with a custom shell theme. [TEST] |
| B1-20 | Custom component deploy of the project `tests/custom-component/uibm-hello` (scope `x_906694_uibm_cc`). Deploy, deploy again, then run `generate-update-set`. | The rows for each table. Whether the sys_ids are the md5 values. The `sys_update_xml` rows after the deploy. What the second deploy changes. | none in the catalogue; Chapter 12 | 45, 46 | Run on 2026-11-27 in two rounds. [TEST] Round 1: two deploys without `--force`. Round 2: a hand-made node, a check in UI Builder, a deploy with `--force` in the component's own scope, and a role test. Round 3: a deploy with `--force` against a live page variant in that scope, and a second role test. `generate-update-set` did not run. Results: `notes/instance/component-deploy-test.md`. |

Rules for this batch:

- Every write goes to the PDI dev435256 only.
- A person signs in. No test types a password.
- B1-20 never uses `--force` in a scope that holds pages (section 18.3.6). The test project has its own new scope for this reason.
- Each builder sweep ends with a read of the rows. Save them as fixtures for comparison method F.

Tests B1-01 to B1-05 and B1-12 ran on 2026-11-27. [TEST] A first run stopped at the login page of the PDI and wrote nothing. The second run loaded, previewed and committed 30 sets. Section 18.2.1 gives the results. The notes file `notes/instance/import-tests.md` names the runs T1 to T6 and "Critic 12". This table maps the names.

| Run in the notes | Test here | Sets on the PDI |
|---|---|---|
| T1 | B1-01 | UIBM IT 1 |
| T2 | B1-02 | UIBM IT 1 |
| T3 | B1-03 | UIBM IT 3A to 3L |
| T4 | B1-04 | UIBM IT 4A to 4G |
| T5 | B1-05 | UIBM IT 5 |
| T6 | UIBT-02 with a page (scoped import) | UIBM IT 1S |
| Critic 12 | B1-12, UIBT-08 | UIBM IT 12A to 12H |

These parts did not run in the batch: the form save of B1-05 (test UIBT-00f made it later), the `scratchPad` part of B1-03 (test UIBT-102 made it later), and the `display_value` and `type` parts of B1-04 (test UIBT-105 made them later). The audience part and the "delete the default variant" part of B1-12 did not run either. [UNSURE]

Two more tests were next in line after the batch. The first was the Fluent target (questions 37 to 39). Tests UIBT-80 to UIBT-83 ran it on 2026-11-27. Question 37 is answered. Question 38 was answered in part on 2026-11-27 and in full on 2026-11-28, after a real Save in UI Builder. Question 39 is open. [TEST] The second is `wbApplicabilityConfigId`: an audience sys_id against the app config sys_id (question 32). Test UIBT-50 covered the app config form only. [TEST]

The batch overlaps with the phases below. B1-04 and B1-05 cover most of phase 0. B1-12 covers UIBT-08. After the run of 2026-11-27, UIBT-00b, UIBT-00c and UIBT-08 are done. UIBT-00f is done too, after a second run on the same day. UIBT-00a and UIBT-00d are done in part. UIBT-00e was open then. It passed later on the same day (section 18.9.7). [TEST] Keep one test index for both, and mark a phase test as done when a batch test proved the same thing.

**Click sweeps T1 and T2: the cases UIBS-04 to UIBS-28.** The two sweeps ran on 2026-11-28 on dev435256, as `admin`, on UI Builder 30.1.12, in Global. [TEST] The summaries are `notes/instance/sweep-results-T1-clicks.md` and `notes/instance/sweep-results-T2-clicks.md`. The detail of each case is in `tests/uibt/UIBS-<nn>/result.md`. The results say what the builder writes. A runtime check ran only where the row says so.

| Case | Sweep | Status | Result in short | Not done |
|---|---|---|---|---|
| UIBS-04 overlays | T1 | SKIPPED as settled | Test B1-08 (sweep S2) settled it. | Non-default resizable, padding and close button values |
| UIBS-05 viewports, sub pages, tabs | T1 | SKIPPED as mostly settled | Test B1-15 (sweep S3) settled most of it. | 7 points stay open: hide a tab, Replace with viewport tabs, data driven tabs, contextual sidebar tab and others |
| UIBS-06 presets and bundles | T1 | SKIPPED as settled | Test B1-10 (sweep S3) settled it. | The preset menu on a repeater |
| UIBS-07 data resource sweep | X3 | PARTIAL (run in sweep X3-clicks) | 31 stock data resources written by the builder: every input with its default as `JSON_LITERAL`; the five mutating ones `EXPLICIT`, all others `EAGER`; Data visualization `REST`; proxies `CLIENT_STATE`; both route maps in the picker. 8 of 9 open points settled, 1 in part (chapter 5, section 5.7.4). | Client Information proxy, Now Assist skill, GlideRecord Query, a bound input made by clicks |
| UIBS-08 scripted values, formulas | T1 | SKIPPED as partly settled | Tests B1-13 and B1-11 settled part. | PICK, RANGE, SUM, TRANSLATE and array conditions in a formula |
| UIBS-09 select, Save, duplicate, delete | T1 | PARTIAL | `align` and the other defaults come from the select, not from the Save. | Duplicate of a component; an underscore in a client state name |
| UIBS-10 conditional, repeater styles, utility, dock | T1 | SKIPPED as partly settled | Tests B1-06, B1-08 and B1-09 settled part. | A condition plus an Always branch; Enable styles on a repeater |
| UIBS-11 create experience dialog | T1 | PARTIAL | Four shells in Global with `root_macroponent` and `parent_app` (section 18.5). An empty Roles field still makes the ACL. The used-path message. | The `x_` scope run: it needs a change of the session application |
| UIBS-12 experience settings | T1 | PARTIAL | Title, description, landing path and URL path. Roles and theme are not editable there. No Utilities section. The URL path change did not rename the ACL. | 6 points skipped as settled by test B1-16 |
| UIBS-13 styles and layout panels | T1 | PARTIAL, 1 of 8 steps | A Styles panel edit drops a flat `styles` map. | 7 steps |
| UIBS-14 test values, URL parameters | T1 | MOSTLY SKIPPED as settled | New: a parameter name must be one word. The settings Save writes the route only. | The rest is settled by tests B1-14 and UIBS-03 |
| UIBS-15 page settings, variants, delete | T1 | PARTIAL, 8 steps | Variant rename, duplicate, audience add and change, page rename, variant from a template, delete of the default variant, **Delete page** removes only the route. | A store variant with an `x_` application (needs a scope change); "Update layout" |
| UIBS-16 page collections and controllers | T2 | PASS in part | Create dialog mapping, `metadata.extensionPointToUse`, tab label from `sys_ux_app_route.name` (runtime check), `recordCountLimit`, six Form controller switches. | The contextual side panel of a record page |
| UIBS-17 page templates | T2 | PASS | A modern template gives a deep copy. A legacy template offers "Use the original page" or "Copy contents". `gr:task` fills a real task sys_id. | The message hook row |
| UIBS-18 named global application | T2 | SKIPPED | It needs a change of the session application and a second user. | All 10 points |
| UIBS-19 performance settings, property editors | T2 | PASS | `cachePolicy`, `headers`, `renderStrategy`, `sys_ux_screen_attrs.advanced_performance_settings`; the `required_translations` defect; image and saved filter storage. | Image upload, image URL, "Save Filter" |
| UIBS-20 issues panel and scan | T2 | PASS | `sys_ux_diagnostic_rule_dismiss.dismiss_targets`; "Scan all issues" shows counts; "See more" opens the route `experience-assistant`. | |
| UIBS-21 dashboard saved by a user | T2 | PARTIAL | An in-line dashboard writes `par_dashboard*` rows only (runtime). The route form of the older "Dashboard viewport" could not be made by clicks. | Both open points stay open |
| UIBS-22 runtime user actions | T2 | PARTIAL | Sort, list panel, My list, tabs in `localStorage`, Personalize form, Display switches, start page, All menu editor (runtime, as `admin`). | Tab hover, dashboard preference, pin and visualization, activity stream, search scope; a second user |
| UIBS-23 editor and builder home | T2 | PARTIAL | `uib.recents`, `uib.favorites`, `uib.homepage.mode`, `glide.ui.udc.theme.variant`; undo crosses a Save; an undone performance setting is not written back. | Experience list rule, global search, update notice, create application, presence, edit page from runtime |
| UIBS-24 two editors on one page | T2 | SKIPPED | It needs two users in two browser sessions. | 1 point |
| UIBS-25 other builders | T2 | PARTIAL, 3 of 7 builders | Create > Controller writes 3 rows, Create > Preset 1 row, Create > Component 4 rows. | App Engine Studio, Workspace Builder, guided tour, SOW Admin Center, preset script |
| UIBS-26 UI interaction builder | T2 | SKIPPED | It needs a browser profile with no extensions. The Diagram Builder data rows are missing on dev435256. | 4 points |
| UIBS-27 ATF steps | T2 | PARTIAL | "Open Workspace Page" stores the path without the host. "Test Page" has string variables only. | The "Test Page" step could not be saved; no step was run |
| UIBS-28 Platform Analytics dashboards | T2 | PARTIAL | A Technical editor dashboard makes a page in the experience "Advanced Dashboards" (runtime). | Convert to page, migration |

Counts. Sweep T1: 5 cases run in part, 1 case run for one step, 5 skipped with a reason, 1 not run. Sweep T2: 3 PASS, 1 PASS in part, 6 PARTIAL and 3 skipped. Five cases were skipped as settled by earlier sweeps: UIBS-04, 05, 06, 08 and 10. Three cases need a scope change or two users: UIBS-18, UIBS-24, and the `x_` parts of UIBS-11 and UIBS-15. UIBS-07 did not run in T1. Sweep X3-clicks ran it later (PARTIAL). UIBS-26 needs another browser profile.

**Sweep X3-clicks: the cases UIBS-07, UIBS-40 and UIBS-41.** The sweep ran on 2026-11-28 in the evening on dev435256, as `admin`, on UI Builder 30.1.12, in Global. [TEST] It used the experience "UIBM X3 Clicks" (`uibm-x3c`, pages p1 to p8). The summary is `notes/instance/sweep-results-X3-clicks.md`. UIBS-40 and UIBS-41 are second-backlog click cases. The same sweep ran the write test UIBT-208 on page p8.

| Case | Status | Result in short | Not done |
|---|---|---|---|
| UIBS-07 data resource sweep | PARTIAL | See the row above. 8 of 9 open points yes, 1 partly. | See the row above |
| UIBS-40 named slots, nested repeaters | PASS (B, S, R) | Named-slot parents get `overrides.composition` only, with `slot:"<name>"` on each child; every child sat in its slot at runtime. A default-slot parent gets `overrides.layout`. Nested repeater: inner `REPEATER_ITEM_BINDING` `{category:"value", address:["items"]}`, outer item `{category:"parent", address:["value","name"]}`. 6 of 8 points yes, 2 partly. | Why the headings in the Card base header slots have a height of 0 |
| UIBS-41 small stored values | PARTIAL | "Open in new tab" unticked = `external.target:"_self"`; "Screen is dirty" = `isDirty:true`; an emoji survives a UI Builder Save; the field picker writes `"caller_id,caller_id.email"`; Network = `{"active":true,"delay":45,"policy":"NETWORK_ONLY"}` with `headers:{}`; the issue badge clears at the first event. 8 points yes, 4 partly, 18 not settled. | 17 points not run (alert `content`, images and icons, saved filter, others); 1 observation only (`align`) |

Sweep T2 ended early. At 18:12 Denver time a helper clicked a user-menu entry by position, and the entry was "Log out". The shared admin session lost its login, and all browser work stopped.

What the builder writes, in short. The chapters have the detail.

| Click | Rows or keys | Chapter |
|---|---|---|
| Page settings > **Delete page** | DELETE `sys_ux_app_route` only | 3 (3.12) |
| Page settings > General: name, URL path, parameter | UPDATE `sys_ux_app_route` only | 3 (3.12) |
| Variant > Duplicate | INSERT `sys_ux_screen`, `sys_ux_macroponent`, `sys_uib_screen_test_values` | 3 (3.12) |
| Experience settings: Title, Description, Landing path, URL path | `sys_ux_page_registry.title`, `sys_ux_app_config.description`, `sys_ux_app_config.landing_path`, `sys_ux_page_registry.path` | 3 (3.20), 15 (15.4.2) |
| Create > Experience, per shell | `sys_ux_app_config`, `sys_ux_page_registry`, ACL `now.<path>.*` | 3 (3.4) |
| Select a component, Save | default properties and `preset` on that node only | 4 (4.15) |
| Styles tab edit on a flat `styles` map | node `styles` = `{"default":{…}}` | 4 (4.4.7) |
| Manage performance settings | `data[].cachePolicy`, `data[].headers`, node `renderStrategy`, `sys_ux_screen_attrs` | 4 (4.6.6), 16 (16.15.2) |
| Create > Page collection; Tabs > Add a page collection | `sys_ux_extension_point`; `items[]`, `extensionPoints[]`, a headless viewport child | 8 (8.3.7), 7 (7.13.4) |
| Use template | 5 to 12 rows, a deep copy; legacy "Use the original page": 5 rows | 8 (8.2.12) |
| Create > Controller, Preset, Component | 3 rows, 1 row, 4 rows | 8 (8.7.2) |
| Dismiss an issue, Save | `sys_ux_diagnostic_rule_dismiss` | 16 (16.14.1) |


### 18.13.5 Phase 0: the write path

These tests settle the open questions 1 to 9. They need no new page content. Tests B1-04 and B1-05 of the first batch cover the same ground. Run the batch tests first, and run a test of this table only when the batch left its question open.

| Test | Catalogue | What to generate | Checks | Settles question |
|---|---|---|---|---|
| UIBT-00a | F-EXP-001 | Re-import of our own test rows: set A in Global with new ids | I, Q, B, R, F. **Ran as B1-01 and B1-04**, but question 6 is open. [TEST] | 3, 5, 6, 7 |
| UIBT-00b | F-EDT-296, F-SET-029 | One `sys_ux_data_broker_transform` with empty `api_name`, and one `sys_ux_page_property` with empty `unique_name` | I, Q. **Ran as B1-05.** [TEST] | 2 |
| UIBT-00c | F-EXP-001 | Set A with the small wrapper | I, Q. **Ran as B1-04.** [TEST] | 4 |
| UIBT-00d | F-EXP-001 | Set A with only the fields marked G | I, Q, B. **Ran in part as B1-04**: a set with no empty elements. A set with only the fields marked G is not run. [TEST] | 8 |
| UIBT-00e | F-PAGE-007 | Set B, then the same sys_ids again with a changed layout | I, Q. **PASS** (I, Q, R). Base: the 12 rows of UIBT-23-XML, not a bare set B. The changed row collides in the preview. With `update_guid_history` that names the earlier `update_guid`, the preview is clean and the commit works. [TEST] | 9 |
| UIBT-00f | F-EDT-198 (page content) | A set B page row with faults in `composition`: a node with no `definition`, a script sys_id that no row has, a duplicate `elementId`. Import it, then open the row on a form and save it. | I; read the `Validation results` messages. **Import part ran as B1-05** with cut-off JSON only. **Done.** **The form save ran on dev435256**, with one fault for each save. The three faults gave no message. The script reference used the real shape. A fourth fault in the layout model gave a message (section 18.8). No save was stopped. [TEST] | 1, 41 |

### 18.13.6 Phase 1: experience, pages and variants (catalogue part 17a)

The column "Result" gives the state after the run of 2026-11-27. The letters in brackets are the checks that ran. Check I ran for no test of this table: the rows went in through the Table API. [TEST]

| Test | Feature | What to generate | Checks | Result |
|---|---|---|---|---|
| UIBT-01 | Empty experience, Workspace App Shell, Global | Set A | I, Q, B, R, F | **PASS** (Q, B, R, F). The rows are stored as sent. They equal the builder-made rows apart from names and ids. With no page, the URL shows "Page not found". [TEST] |
| UIBT-02 | Empty experience in an `x_` scope | Set A in `x_906694_tt10` | I, Q, B, R (`/x/906694/...`), F. **Ran with a page** (set UIBM IT 1S): I, B and R passed. [TEST] | No new run. See the Checks column. |
| UIBT-03 | Empty experience in a named global app | Set A in the app `e50fc91ae89342c9bb1e4b6cf36f6751` | I, Q, B, R (`/now/...`) | **PASS** (Q, B, R). `sysparm_transaction_scope` puts all rows in the app. The URL prefix is `/now/`. UI Builder shows the app as the scope. [TEST] |
| UIBT-04 | Page with one variant | Set B | I, Q, B, R, S, F | **PASS** (Q, B, R, S, F). The page opens in the editor. The runtime shows "No content available" for the empty page. The first Save adds its own test values row. [TEST] |
| UIBT-05 | Required and optional URL parameters | Set B with `fields` = `table,sysId` and one optional parameter; matching `props` | I, Q, B, R with a full URL; N with a missing parameter | **PASS** (Q, B, R, N). The parameter values show in the heading. A missing required parameter gives "Page not found". [TEST] |
| UIBT-06 | Second variant with a condition | One more screen and macroponent, `screen_condition` = `table=incident`, `order` = `-10` | I, Q, B, R | **PASS**, one user (Q, B, R). The variant with the condition shows for an incident. The default variant shows for a problem. [TEST] |
| UIBT-07 | Variant with an audience | `sys_ux_applicability` + `sys_ux_applicability_m2m_screen` | I, Q, B, R as two users | **PASS** (Q, R as three users; 2026-11-28). The audience has `role_names` only. The audience variant has `order` -10 and the default has 0. The user with the role and `admin` get the audience variant. The user without the role gets the default variant. The instance filled `api_name`. I and B did not run. [TEST] |
| UIBT-08 | Variant order | Two screens, no condition, orders `0` and `10`; then both `0` | I, R; settles questions 20 and 21. **Ran as B1-12.** Question 21 is answered. Question 20 is answered in part. [TEST] | No new run. See the Checks column. |
| UIBT-09 | Route ACL and roles | Set A with a custom role on the ACL | I, Q, R as a user with and without the role | **PASS** (I, Q, R as five users; 2026-11-28). The role and the ACL pair `now.uibm-t09.*` import by update set with 0 problems. The user with the role gets the page. The user without it gets "Access Denied" with HTTP 200. A user with only `canvas_user` gets "Access Denied" too. [TEST] |
| UIBT-09 task 2 | Pages with no own route ACL, as non-admin users | "UIBM Gen C" (no own ACL) and "UIBM T23X" (ACL with `canvas_user`) | R as users with no role and with only `canvas_user` | **DONE** (2026-11-28, result in `tests/uibt/UIBT-09/result.md`). A page with no own ACL falls under the two `ux_route` ACLs named `*`. `canvas_user` opens it. A user with no role gets "Access Denied". A specific ACL wins over `*`. No base role is needed for the shell. [TEST] |
| UIBT-10 | Experience settings: header and footer | Changed `chrome_header` and `chrome_footer` values | I, Q, B (settings page), R | **PASS** on a portal shell (Q, B, R). Header and footer render on Portal App Shell (Deprecated). Nothing visible changes under Workspace App Shell. [TEST] |
| UIBT-11 | Workspaces menu entry | `sys_ux_registry_m2m_category` | I, Q, R (menu after a new login) | **PASS** (Q, R; PARTIAL on 2026-11-27). The one row is enough. The menu of the running session was stale: it did not list the experience 6 hours later. A new session (impersonated `uibm.roletest`) lists it. No row was changed. Test UIBT-143 later saw a new entry after one page reload. So a reload was enough in two tests (UIBT-143 and PV110-T7) and not in two others (UIBT-11, and PV110-T7 in round 2); the cause is not known [UNSURE]. The menu also filters by route access. I did not run. [TEST] |
| UIBT-12 | Nested page in a viewport | Parent page with a viewport node; child route with `parent_macroponent` and `parent_macroponent_composition_element_id` | I, Q, B, R; N without a load handler | **PASS** (Q, B, R, N). The child shows inside the viewport at the parent URL only with a `MACROPONENT_READY` handler. [TEST] The first reading of the child URL was wrong: `/home/sub/child` opens the child as its own full-size screen and hides the parent (test UIBT-117, section 18.6.2). [TEST] |
| UIBT-13 | Portal shell and UXR Base Experience Shell | Set A with the other two shells | I, Q, B, R | **PASS** (Q, B, R). Portal App Shell, Portal App Shell (Deprecated) and UXR Base Experience Shell all render and open in UI Builder. [TEST] |
| UIBT-14 | Page added to a store workspace | Route, screen collection, screen and macroponent on the Service Operations Workspace app config | I, Q, B, R | **PASS** (Q, B, R). The page opens at `/now/sow/uibm-t14` as a workspace tab and in the editor. The store rows are untouched. [TEST] |

### 18.13.7 Phase 2: the editor (F-EDT)

The column "Result" gives the state after the run of 2026-11-27. The letters in brackets are the checks that ran. All rows went in through the Table API, in Global. Check I ran only for UIBT-23-XML. [TEST]

| Test | Feature | What to generate | Checks | Result |
|---|---|---|---|---|
| UIBT-20 | Components with literal properties | Set C with the heading and the button only | I, Q, B, R, S | **PASS** (Q, R, B, S). A Save with no edit wrote only `bundles` = `[]`, `sys_ux_screen.event_mappings` = `[]` and one test values row. [TEST] |
| UIBT-21 | Minimal node | A node with only the properties that differ from the default | I, B, R, S; settles question 12. **I, B and R ran as B1-03.** S is not run. [TEST] | No new run. See the Checks column. |
| UIBT-22 | Client state parameter and state binding | `state_properties` + `STATE_BINDING` | I, Q, B, R | **PASS** (Q, R, B). The label shows "hello state" and "Count: 5". The editor lists both parameters. [TEST] |
| UIBT-23 | Event mapping to a client script | Set C in full | I, Q, B, R, S; N with the script row left out. **Ran. Passed for B and R** (section 18.6.3). We wrote the rows through the Table API, so I did not run. The notes record no run of S or N. The route ACL pair was left out. Access by a user who is not an admin is untested. [TEST] | No new run of this test. See the Checks column and the row UIBT-23-XML. |
| UIBT-23-XML | Set C as an update set file | The rows of "UIBM Gen C" as update set XML under new sys_ids and the path `uibm-t23x`, with the route ACL pair of set A | I, Q, R, B | **PASS** (I, Q, R, B). 0 preview problems for 12 rows. The commit works. The page shows "Clicks: 2" after two clicks. UI Builder opens it and shows "Roles: canvas_user". A user with only `canvas_user` opens the page. A user with no role gets "Access Denied" (test UIBT-09). [TEST] |
| UIBT-24 | Set client state from an event | `EVENT` target `sn_uxf.MACROPONENT_STATE_UPDATE_REQUESTED`, three payload forms | I, B, R | **PASS** (Q, R, B). All three payload forms set the state: `JSON_LITERAL`, `MAP_CONTAINER` and `CLIENT_TRANSFORM_SCRIPT`. [TEST] |
| UIBT-25 | Platform data resource, eager | Look up multiple records + `DATA_OUTPUT_BINDING` | I, Q, B, R | **PASS** (Q, R, B). The page shows "Rows: 3" and the number of the first row. [TEST] |
| UIBT-26 | Data resource operation | `DATABROKER_OP` `REFRESH` and `EXECUTE` (Create Record, `EXPLICIT`) | I, B, R | **PASS** (Q, R, B). `EXECUTE` made one incident. `REFRESH` moved the count from 0 to 1. The count does not refresh by itself. [TEST] |
| UIBT-27 | Transform broker with ACL | Set D + a page that binds its output | I, Q, B, R; N without the ACL; N with operation `read` | **PASS** (I, Q, R, both N; 2026-11-28). The `execute` ACL works for `admin` and the role holder; another user gets status 403. No ACL: status 403 for all, also for `admin`. `read` ACL: status 403 for all, also for `admin`. The call is `/api/now/uxf/databroker/exec/macroponent`, HTTP 200, with the status per data resource. B did not run. [TEST] |
| UIBT-28 | Data resource events | Mapping on `sn_uxf.DATA_FETCH_SUCCEEDED` to a script | I, B, R | **PASS** (Q, R, B). The mapping in `data[].eventMappings` ran the client script. [TEST] |
| UIBT-29 | Formula values | `CLIENT_TRANSFORM` with `CONCAT`, `IF`, `LEN`; `BINARY`, `UNARY` in `isHidden` | I, B, R | **PASS**, one finding (Q, R, B). `CONCAT`, `IF`, `BINARY` and `UNARY` work. `LEN` returns 0 for a string. [TEST] |
| UIBT-30 | Scripted property | `sys_ux_client_script` with `type` = `transform` + `CLIENT_TRANSFORM_SCRIPT` | I, Q, B, R | **PASS** (Q, R, B). The heading shows "Scripted: WORLD". The script row name is not a key. [TEST] |
| UIBT-31 | Context bindings | `CONTEXT_BINDING` with `props`, `session`, `app` | I, B, R | **PASS** (Q, R, B). The categories `props`, `session` and `app` work. The shell supplies `appId`. [TEST] |
| UIBT-32 | Container with children and nested layout | `overrides.composition` + `overrides.layout`, flex and grid | I, B, R, S | **PASS** (Q, R, B, S). Flex and grid render as written. The Save rewrote only the node that was selected. [TEST] |
| UIBT-33 | Repeater | `REPEATER` node + `REPEATER_ITEM_BINDING` | I, B (select and delete the repeater), R | **PASS** (Q, B, R). Three items render. The editor selects the repeater, deletes it and restores it with Undo. [TEST] |
| UIBT-34 | Link to a page | Relay event row, `dispatched_events`, `EVENT` target, `sys_ux_screen.event_mappings` | I, Q, B, R | **PASS** (Q, B, R). The four-part form and two short forms all open the target page. [TEST] |
| UIBT-35 | Modal | Modal node + modal relay + screen mapping to `sn_canvas_core.MODAL_SELECTED` | I, B, R | **PASS** (Q, B, R). The custom modal opens and closes. The editor lists it under Overlays > Modals. [TEST] |
| UIBT-36 | Tabs | Tab set viewport with `items` and child nodes | I, B, R | **PASS** (Q, B, R). Two local container tabs swap the content. Other tab types were not tested. [TEST] |
| UIBT-37 | Page-level handlers | `internal_event_mappings` with `MACROPONENT_READY` | I, B, R | **PASS** (Q, B, R). The page ready handler ran. The editor shows it under "Page ready". [TEST] |
| UIBT-38 | Handled event of the page | `sys_ux_event` + `handled_events` + a key in `internal_event_mappings` | I, Q, B, R | **PASS** (Q, B, R). The button fires the event, and the page mapping runs the script. [TEST] |
| UIBT-39 | Client script include | `sys_ux_client_script_include` + `includes` + `imports[...]` | I, Q, B, R; question 28 in two scopes | **PASS**, Global case only (Q, B, R). The include works. Question 28 stays open. [TEST] |
| UIBT-40 | Translated text | `TRANSLATION_LITERAL` + `required_translations` | I, Q, B, S | **PASS** (Q, B, S, R). The insert built `required_translations` again from the page JSON. The Save changed no page JSON. [TEST] |
| UIBT-41 | Styles | Node `styles` in flat form and in `{"default":{...}}` form | I, B, R, S | **PASS** at runtime, **PARTIAL** in the editor (Q, B, R, S). The editor does not show the flat form. Write the `default` form. [TEST] |
| UIBT-42 | Responsive layout | `form_factors` + `layout.queries` | I, B, R at two widths | **PASS** (Q, B, R at 1800, 606 and 500 px). The layout and the value switch at 640 px. [TEST] |
| UIBT-43 | Conditional event target | `conditional` on a target | I, B, R | **PASS** (Q, B, R). The gated target runs only when the condition is true. The editor shows the badge "Conditional". [TEST] |
| UIBT-44 | Controller and preset | Form controller in `data` + nodes with `preset` | I, B, R | **PASS** (Q, B, R). The form controller and the "Record title" preset work. [TEST] |

### 18.13.8 Phase 3: workspaces, actions, lists, theming (F-WSP)

The column "Result" gives the state after the run of 2026-11-27. The letters in brackets are the checks that ran. All rows went in through the Table API, in Global. Check I ran for no test of this table. [TEST]

| Test | Feature | What to generate | Checks | Result |
|---|---|---|---|---|
| UIBT-50 | Workspace with standard pages | Set E part 1 as XML | I, Q, B, R | **PASS** (Q, B, R). 23 rows. The home, list and record routes render. UI Builder opens it and writes nothing. [TEST] |
| UIBT-51 | List menu with audience | Set E part 2 | I, Q, R (list page shows the category and lists) | **PASS** (Q, R). The category and two lists show on the list page. [TEST] |
| UIBT-52 | Toolbar item for a custom page | `chrome_toolbar` with a third item | I, Q, R; N with a route that does not exist | **PASS** (Q, R, N). The third item opens the custom page. An unknown route opens "Page not found". [TEST] |
| UIBT-53 | New-tab menu | `chrome_tab` with two tables | I, R | **PASS** (R). The "+" menu shows "New incident" and "New problem". [TEST] |
| UIBT-54 | Record page with a view | `view` page property + `sys_ui_view` | I, R | **PASS** (R). `view` = a `sys_ui_view.name` gives the four-field form. [TEST] |
| UIBT-55 | Workspace home with a dashboard | Six kinds of `par_dashboard*` row, with a `par_dashboard_visibility` row for the workspace. The home page needs no literal. | I, R; settles question 30 | **PASS** (Q, R; 2026-11-28). The home page shows the dashboard with a heading and a donut. A second route with the literal `sysId` in `sys_ux_screen.macroponent_config` opens a chosen dashboard. `par_dashboard_canvas.layout` stays empty. [TEST] |
| UIBT-56 | Form button, client script type | Declarative action assignment (model Form, `client_script`) + `sys_ux_form_action` + layout item + m2m rows | I, Q, R | **PASS** (Q, R). The button shows on the test incident and runs. It needs a `sys_ux_form_action_layout` row and a link row. The platform made the `sys_ux_form_action` row and the layout item. [TEST] |
| UIBT-57 | UXF client action to a page event | Set F | I, Q, R; N without the add-on event mapping; N with a wrong `source_element_id` | **PASS** (Q, R, N, N). A click raises the page event with `sysId` and `table`. Both negative cases give a dead button with no message. The platform made the payload field rows and the mapping row. [TEST] |
| UIBT-58 | Experience-restricted list action | Set F with model List + `sys_ux_action_config` + m2m + `actionConfigId` | I, Q, R | **PASS** (Q, R, N). The action shows only in the test workspace. It ran as a server script, not as a UXF client action. Test UIBT-58b covers the UXF client action. [TEST] |
| UIBT-58b | UXF client action on a list | Set F with model List, on a custom page with a List component that has `actionConfigId` | Q, B, R; N on the platform list page | **PASS** (Q, B, R, N; 2026-11-28), at the first try. A click raises the page event with `sysIds` and `table`. On the platform list page the same button does nothing. [TEST] |
| UIBT-59 | UI action as a workspace button | `sys_ui_action` with the workspace flags + `sys_ux_form_action` + layout item | I, Q, R | **PASS** (Q, R). The UI action shows as a form button with no layout and no `actionConfigId`. It shows in every workspace. The platform made the `sys_ux_form_action` row and the layout item. [TEST] |
| UIBT-60 | Variant added to the theme of the shell | Set G3 | I, Q, R (variant shows in theme preferences) | **PASS** (R; 2026-11-28, batch H-shell-themes). The variant shows as a second swatch on the tile of the published custom theme and applies at once. The dialog writes `glide.ui.polaris.theme` and `glide.ui.polaris.theme.variant`. The variant is linked to our own theme, not to a stock theme. First run on 2026-11-27: rows only. [TEST] |
| UIBT-61 | Whole shell theme | Set G2 | I, Q, R | **PASS** (Q, R; 2026-11-28, batch H-shell-themes). One `m2m_app_theme` row applies the theme to the whole Unified Navigation shell. The lowest `order` is the default. The property `glide.ui.polaris.theme.custom` did nothing. No login or reload was needed. The shell is back on Coral. First run on 2026-11-27: rows only. [TEST] |
| UIBT-62 | Workspace theme | Set G1 | I, Q, R | **FAIL** at R (Q passed). The rows are stored, but no style changed. The shell theme "Coral" wins. The follow-up of 2026-11-28 found the cause: the page asks for the theme of its parent app. It is not a cache effect. [TEST] |
| UIBT-63 | Theme logo | `sys_ux_theme_asset` with an attachment + `sys_ux_theme_m2m_asset` | I, R | **PASS** (Q, R; 2026-11-28) after two changes. The logo shows as `/uxta/<asset sys_id>.assetx`, with the theme colours. It shows only in a Portal App Shell experience with an empty `parent_app`. The image went in through the Attachment API, not as XML parts. A follow-up in batch H-shell-themes gave the experience a second theme row: the lowest `m2m_app_config_theme.order` wins, with no merge. [TEST] |
| UIBT-64 | Sidebar tab on a record page | Route with `parent_macroponent_composition_element_id` = `contextual_sidebar` on a workspace record page | I, Q, R | **PASS** (Q, R) after a change. The `Workspace()` record page has no `contextual_sidebar`. The tab shows on a copy of the Global page "Record". [TEST] |
| UIBT-65 | EVAM card list | The seven `sys_ux_composite_*` tables + the EVAM data resource | I, Q, R | **PASS** (Q, B, R; 2026-11-28), at the first try. Seven EVAM rows and a page with the stock "EVAM Data Resource" and a Data set give six incident cards. UI Builder opens the page and writes nothing. [TEST] |

EVAM is the Entity View Action Mapper. It maps records to cards. Chapter 5 describes its tables.

### 18.13.9 Phase 4: the Fluent target

The column "Result" gives the state after the run of 2026-11-27. The project is `tests/uibt/fluent-app`, with the scope `x_906694_uibm_tf` and now-sdk 4.14.3. [TEST]

| Test | What to write | Checks | Result |
|---|---|---|---|
| UIBT-80 | Set C as `Record()` rows with literal ids as `$id` keys | build, install, Q, B, R; settles question 37 | **PASS** (build, install, Q, B, R). 12 `Record()` and `Acl()` rows install unchanged. The page runs at `/x/906694/uibm-t80/home` and opens in UI Builder. Question 37: yes. [TEST] |
| UIBT-81 | Set D as `Record()` with `api_name` set in the source | install, Q | **PASS** (build, install, Q, extra R). The install keeps `api_name`. The broker runs on a page. [TEST] |
| UIBT-82 | Set E with `Workspace()` plus a `Record()` page and a `Record()` page property with `unique_name` set | install, Q, B, R | **PASS** (build, install, Q, B, R). 51 rows, all unchanged. The page, the list and the home page render. [TEST] |
| UIBT-83 | After UIBT-82: change the page in UI Builder, then run `now-sdk transform` | read what comes back; settles question 38 | **PASS** (PARTIAL on 2026-11-27). First run: four Table API writes; `transform` brought all four back, and a build of the result equals the instance. Second run (2026-11-28): "Edit in original scope" and a real Save. The Save wrote the page row, the screen row and a new `sys_uib_screen_test_values` row. `transform` brought the change back in `composition.json`, with `bundles: '[]'`, `event_mappings: '[]'`, the node keys `preset` and `align`, and one `generated/other` file. The current application of the session stayed `global`. [TEST] |

### 18.13.10 Expected outputs from the Cafeteria app

The Cafeteria app is a small scoped workspace app in a public repository. Videos show the builder step behind almost every one of its UX rows. [GH] So each step has an input in words and an output in rows. That is the form of a transpiler test case. The rows are fixtures for comparison method F. We only read them. We never import them.

| Test | Input: the step in words | Expected output | Catalogue ids |
|---|---|---|---|
| CAF-01 | Create a workspace experience named N in scope S | `sys_ux_page_registry` + `sys_ux_app_config` + the `ux_route` ACL pair + `chrome_header` + `chrome_footer` (set A) | F-EXP-001, F-EXP-016 |
| CAF-02 | Show the workspace in the Workspaces menu at order 500 | one `sys_ux_registry_m2m_category` row | F-EXP-025 |
| CAF-03 | Add an empty page `home` | the five rows of set B, with the empty page row of section 18.6.2 | F-PAGE-007 |
| CAF-04 | Add a record page with the required parameters `table` and `sysId` and four optional parameters | the route row with `fields` and `optional_parameters`; `props` with `mandatory` flags | F-PAGE-018 |
| CAF-05 | Side navigation with Home and List | the `chrome_toolbar` JSON and its `required_translations` | F-SET-022 |
| CAF-06 | New-tab menu with two "new record" entries | the `chrome_tab` JSON and its `required_translations` | F-WSP-026, F-WSP-027 |
| CAF-07 | List menu with 2 categories and 6 lists with columns and filters | the rows of set E part 2 and the `listConfigId` property | F-WSP-066 |
| CAF-08 | Two variants of one page, each for one role | 2 macroponents, 2 screens, 2 test values rows, 2 audiences, 2 `sys_ux_applicability_m2m_screen` rows | F-VAR-002, F-VAR-014, F-VAR-016 |
| CAF-09 | Put one text on a page | the `composition`, `layout` and `required_translations` of section 18.6.3 | F-EDT-199 |
| CAF-10 | Delete a variant | delete rows for the screen, its test values row and its macroponent | F-VAR-025 |

All rows: [GH]. The video for CAF-08 to CAF-10 is [VID ws0r7SJjJvg 1:20].

Three limits apply to these fixtures.

- The app is from 2024. A newer UI Builder writes more keys on a node (section 18.6.3). Compare by meaning, not by text.
- Two pages of the app are template copies. Do not use them as fixtures for hand-written rows (section 18.6.8).
- The repository holds no declarative action that its author made. The action videos of the series have no rows there. [GH]

### 18.13.11 What the test index records

Keep one row per test in a file such as `tests/TESTS.md`.

| Column | Content |
|---|---|
| Test id | `UIBT-23` |
| Catalogue ids | the `F-` ids that the test covers |
| Prompt version | the version that generated the file |
| Scope case | Global, named global app or `x_` |
| File | path of the generated XML |
| Result per check | I, Q, B, R, S, F or N with pass or fail |
| Differences after Save | the keys that UI Builder changed |
| Rule changed | the prompt rule that the test added or corrected |
| Release | the release of the PDI on the test day |
| Left on the PDI | the records that stay for later tests |

### 18.13.12 The backlog of open points

The counts in this section are those of the first backlog, made on the morning of 2026-11-28. A second backlog was built from the text on the evening of the same day, after the tests of that day. It is in `tests/uibt/UNSURE-BACKLOG-2.md`. It counts 1,203 open tags in 1,057 points: 446 tags need a record write test, 252 need clicks, 108 need something that we do not have, and 388 cannot be settled by a test. It ranks 53 remaining test cases.

The file `tests/uibt/UNSURE-BACKLOG.md` lists every `[UNSURE]` tag of this book. It was made on 2026-11-28 from the chapter files. No test ran for it. A tag is one `[UNSURE]` mark. A distinct item is one open point. One item can have tags in several chapters.

The file puts each item into one of five classes.

| Class | Meaning | Tags | Distinct items | Proposed test cases |
|---|---|---|---|---|
| A | A test with record writes on dev435256 can settle it. Read-only sweeps of the instance count too. | 628 | 473 | 59 (UIBT-100 to UIBT-158) |
| B | Only clicks in UI Builder or at runtime can settle it. These tests are sweeps. | 334 | 292 | 28 (UIBS-01 to UIBS-28) |
| C | We cannot test it with what we have. | 65 | 45 | none |
| D | No experiment can settle it. It needs a document, a vendor answer or a desk read. | 306 | 302 | none |
| E | A test that ran has settled it. The tag is stale. | 18 | 14 | none |
| Total | | 1351 | 1126 | 87 |

So the backlog proposes 87 test cases. 59 are record-write cases, UIBT-100 to UIBT-158. 28 are click cases, UIBS-01 to UIBS-28. The file ranks them by their value for a transpiler. First come the shapes and rules that every generated page depends on. The top ten are:

| Rank | Id | Class | Title | Effort | Items | Tags |
|---|---|---|---|---|---|---|
| 1 | UIBT-100 | A | The worked example page of Chapter 4, section 4.19 | M | 2 | 4 |
| 2 | UIBT-101 | A | Event identity: `event.sysId` = `null` and free mapping ids | S | 3 | 6 |
| 3 | UIBT-102 | A | Edge cases of the page JSON | M | 6 | 13 |
| 4 | UIBT-103 | A | Page property rows: the smallest set and name clashes | S | 8 | 10 |
| 5 | UIBT-104 | A | Which business rules and defaults act on an update set commit | M | 11 | 11 |
| 6 | UIBT-105 | A | Update set XML wrapper: the parts that B1-04 left out | S | 6 | 10 |
| 7 | UIBS-01 | B | Toolbox sweep (planned as B1-06) | L | 23 | 24 |
| 8 | UIBS-02 | B | Handler sweep (planned as B1-07) | M | 24 | 24 |
| 9 | UIBT-106 | A | Generated pages as users without the admin role | M | 3 | 14 |
| 10 | UIBT-107 | A | Sets D to G and the theme logo as update set XML | M | 7 | 7 |

Effort S is under 15 minutes. Effort M is 15 to 45 minutes. Effort L is longer.

Three notes on the numbers:

- The counts are those of the file on the day it was made. Later folds change them.
- The file was made before batch H-shell-themes. That batch has since settled part of the proposed case UIBT-140 (theme merge rules), as test B1-19.
- The stale tags of class E were checked one by one after the file was made. Each tag that its test really settles now reads `[TEST]` with the test id.

**Backlog test cases run.** Batch J-backlog1 ran the first six cases on 2026-11-28 on dev435256, as `admin`, with UI Builder 30.1.12. [TEST] The summary is `notes/instance/uibt-results-J-backlog1.md`. Each test has a folder `tests/uibt/UIBT-10x/` with a `result.md`.

| Test | Checks run | Status | Result |
|---|---|---|---|
| UIBT-100 | Q, R, B (Table API); I, Q, R, B (update set) | **PASS** | The page of Chapter 4, section 4.19 works as written on both write paths. `sn_uxf.DATA_FETCH_SUCCEEDED` fires after a `REFRESH`. |
| UIBT-101 | Q, R, B, S | **PASS** | `event.sysId` = `null` works at runtime, with one UI Builder error issue per target. Mapping ids and target ids are free texts. A Save rewrites a plain string alert `content` to `translate(<text>)`. |
| UIBT-102 | Q, R, B; S on one page | **PASS** | An undeclared `props` binding gives an empty value. A root node outside the layout items is not shown. Layout `3.0.0` works. `scratchPad` is editor memory only. Every node needs `eventMappings` for a clean editor. |
| UIBT-103 | Q, R, B; I for one experience | **PASS** | An experience with no page property rows runs, and UI Builder adds the two default rows. `order` breaks no tie: the higher sys_id wins among page properties and among routes. `unique_name` is not unique. |
| UIBT-104 | I, Q, R | **PASS** | A commit applies no dictionary default. It does not run "Enforce unique URL path" or "Update Ux Route ACLs". It does not fill `required_translations`. A read shows `sys_ux_applicability.api_name`; test UIBT-226 later showed that the value is calculated and not stored. |
| UIBT-105 | I, Q, R | **PASS** (PARTIAL until the Share file was committed) | A wrong `display_value`, a wrong type label and another field order are harmless. `sys_update_xml.name` must be `<table>_<sys_id>`. `sys_update_name` is computed when the payload has none. One third-party Share file was first loaded and previewed only. After the owner allowed it on 2026-11-28, the file was committed: 3 `table_not_found` errors, each solved with "Skip remote update", then 17 of 20 rows inserted. The component works. |

The batch settled 39 points: 36 backlog items and 3 extra points. 24 items are settled in full and 12 in part. Two click cases of the backlog also ran as sweeps: UIBS-01 as test B1-06 and UIBS-03 in sweep S4-settings (section 18.13.4).

Batch O-fluent2 ran four more cases on 2026-11-28 on dev435256, as `admin`, with now-sdk 4.14.3. [TEST] The summary is `notes/instance/uibt-results-O-fluent2.md`. The Fluent project is `tests/uibt/fluent-app2`, with the scope `x_906694_uibm_tg` and the name "UIBM T132 Fluent 2". It was installed four times.

| Test | Checks run | Status | Result | What was not done |
|---|---|---|---|---|
| UIBT-132 | build, install, Q, R; N for three build cases | **PARTIAL** | 12 of 18 open points settled. `deploy` is an alias of `install`. `Workspace()` with no `tables` builds a package with no workspace, and the build still says success. A partial `defaultRecordOverrides` entry empties the other fields. `Record()` on `sys_ux_list` works. The word wrap key stops the build after a `transform`. XML in the `metadata` folder installs. A second install of an equal source changes nothing. | A change of an installed row on a classic form (4 points): the test session could not use the link "To edit this record click here". The three points on a Global application: forbidden for the batch. Checks I and S. |
| UIBT-133 | build, install, Q, R | **PASS** | An `Acl()` of type `ux_route` with `table` and `field` gives the name `<table>.<field>`. Transform data brokers and scriptlets with inline text and with `Now.include` arrive with no change and run. | The effect of the ACL on access. `sys_ux_client_script_include`. |
| UIBT-153 | build, install, Q, R, `transform` round trip | **PASS** | `Dashboard()` builds, installs and shows as the workspace home. The names `list-simple` and `indicator-scorecard` give "Unknown error occurred"; the sys_ids work. `transform` drops editor keys of `component_props`, and the next install removes them from the row. | The name `filter`. A pivot table widget. A Save in the real dashboard editor. |
| UIBT-154 | build, install, Q, R | **PARTIAL** | `UiPage()` builds and runs with a plain TypeScript entry file. The install drops `engine: 21` with no error. `class="-polaris"` changes nothing that we could measure on plain HTML. A workspace toolbar item opens the UI Page through `sn-canvas-iframe`. | The React part of the recipe: `@servicenow/react-components` was not installed. So the event detail shape is open. The editor was not opened. |

Batch O settled 22 open points in full and 2 in part. 6 points stay open. Chapter 13, section 13.20, lists the SDK defects and traps of this batch in one table.

Batch W-fluent3 ran one case of the second backlog on 2026-11-28 on dev435256, as `admin`, with now-sdk 4.14.3. [TEST] The summary is `notes/instance/uibt-results-W-fluent3.md`. The Fluent project is `tests/uibt/fluent-app3`, with the scope `x_906694_uibm_th` and the name "UIBM T226 Fluent 3". It was installed five times, from 19:00 to 19:07 Denver time.

| Test | Checks run | Status | Result | What was not done |
|---|---|---|---|---|
| UIBT-226 | build, install (F), Q | **PASS** for the Fluent column, by reads only | 18 "Not tested" cells of the Fluent column of section 18.8.1 are filled. An install runs none of the rules tested. It applies dictionary defaults. It drops a row with a duplicate stored `api_name` and still says "Installation completed". `api_name` of audiences and includes is a calculated field and is not stored. `specificity` is not computed, and no helper row of an action is made. A row removed from the source is deleted. | Checks R, B, S, I and N: the Chrome session was signed out. The Table API cells and the update set cells that are still open. A row changed on the instance and installed again. |

Batch W settled 17 open points in full (V-0973 to V-0975, V-0977, V-0979 to V-0991, the Fluent cell of each) and 1 in part (V-0976, `decision_type`). It also corrected three older cells: "Dictionary defaults" for Fluent, and "Filled" for `api_name` of audiences and includes on a commit and on Fluent. Chapter 13, section 13.20, has the new traps.

Batch X1-access3 ran three cases of the second backlog on 2026-11-28 on dev435256, with real logins of test users. [TEST] The summary is `notes/instance/uibt-results-X1-access3.md`.

| Test | Checks run | Status | Result | What was not done |
|---|---|---|---|---|
| UIBT-200 | Q, R as test users and a guest | **PARTIAL** | The refusal is in the HTML document of the page URL (`forwardedRoutes` to `custom403`). The same document asks for the data of the real page. Table ACLs and role-bound `execute` ACLs hold for a refused user; the route ACL alone gives the data no protection. An empty Roles field lets every logged-in user in. | The include buttons of the UIBT-120 pages as a user without admin. |
| UIBT-206 | Q, R as test users | **PASS** | The five-step variant rule: a fitting `sys_ux_screen.screen_condition` ranks above `order` and comes after the audience step. Scripted condition rows inside a viewport changed nothing by URL. | A viewport loaded by a handler or by tabs. |
| UIBT-207 | I (for the ACLs), Q, R as test users and a guest | **PASS** | Scripted route ACLs follow the name rule; role row AND script. `auth_routes` works on the Portal App Shell. `sys_ux_route_permission` shares route records. A guest gets no data on a public page, and the page names every route. | `admin` on a scripted ACL with `admin_overrides` = false. |

Batch X2-backlog6 ran four cases of the second backlog on 2026-11-28 on dev435256, as `admin`, with no impersonation. [TEST] The summary is `notes/instance/uibt-results-X2-backlog6.md`.

| Test | Checks run | Status | Result | What was not done |
|---|---|---|---|---|
| UIBT-201 | I, Q, R, B (one page), N | **PASS** (raw role name PARTLY) | A commit runs neither "Disallow >1 page registries per UX App" nor "Check base url path depth". A raw role name in `sys_ux_applicability.roles` is stored as written. A second commit with an empty `sys_policy` does not clear `read`. A custom page with `read` shows no read-only banner in UI Builder (Chapter 16, sections 16.4.11 and 16.8.3). | The runtime match of a raw role name for a user without admin; a Save on the `read` page. |
| UIBT-202 | Q | **PARTLY** | "Reapply Changes" applies the vendor file again and does not bring the customer version back. "Save Merge" on a page row rewrote the record with no field change. The long fields of a client script cannot be merged on the form, also in the app scope. "Duplicate" copies the `sys_ux_addon_event_mapping` rows (Chapter 16, sections 16.9.3 and 16.9.18). | "Reviewed and Retained" on the form, the plain value "Reviewed", a merge with a changed value, the import of a file with a shipped sys_id. |
| UIBT-204 | Q, R, B, S | **PASS** (`INTERACTION` PARTLY) | `"sysId": null` works at runtime for ten more events (12 in all). Two mappings with one `eventMappingId` and two targets with one `targetId` all run. An `INTERACTION` target loads the interaction from a registry (Chapter 4, section 4.5.2). | What a working interaction shows; editing one of two handlers with one id. |
| UIBT-205 | Q, R | **PASS** | A route into `modalContainerViewport` must name the page that holds it. With two routes the modal uses the nested one and the URL the plain one. An empty `alias_route` works. The `sys_ux_dependent_route` row had no visible effect (Chapter 3, sections 3.8 to 3.10). | `defaultRoute` of a copied list page; what a sub page can reach. |

Batch X3-clicks ran one write test of the second backlog on 2026-11-28 on dev435256, as `admin`, beside three click cases (section 18.13.4). [TEST] The summary is `notes/instance/sweep-results-X3-clicks.md`.

| Test | Checks run | Status | Result | What was not done |
|---|---|---|---|---|
| UIBT-208 | Q, R | **PARTIAL** | After a Create Record the new sys_id is at `event.payload.data.output.data.GlideRecord_Mutation.insert_<table>.sys_id.value`. `EXECUTE` uses only the operation payload; an empty payload fires `DATA_OP_SUCCEEDED` and makes nothing. `cachePolicy.ttl` is in milliseconds, and the cache survives a page reload (Chapter 5, sections 5.6.4, 5.7.1 and 5.8.3). | A call of a broker with an empty `api_name` by name; field ACLs on a GraphQL broker (needs a test user); a hard reload. |

Batch X4-components ran the custom component cases on 2026-11-28 on dev435256, with `snc` and the extension `ui-component` 30.2.0. [TEST] The summary is `notes/instance/uibt-results-X4-components.md`.

| Test | Checks run | Status | Result | What was not done |
|---|---|---|---|---|
| UIBT-155 | Q, R, B (read-only), N | **PARTIAL** | Every manifest key traced to its field (Chapter 12, section 12.5.8). The key `id` sets the sys_id. A same-tag project in another scope takes over the tag at run time. Two components in one scope work. | `develop`, a move with the `Default` update set, `shortcuts`, lifecycle actions. |
| UIBT-156 | Q, R | **PARTIAL** | A non-admin deploy into an admin-made scope prints "Finished deploying!" and writes empty `sys_ux_lib_component_attr` rows. | The `isScopeAdmin` check and the cause of the REST session refusal. |
| UIBT-157 | Q (read-only) | **PARTIAL** | Stock property shapes: Stepper items have `id`, `label`, `progress` and `disabled`; a Kanban lane uses `_style_`, not `styles`. | No page was written or rendered. |
| UIBT-158 | none | **NOT RUN** | No time was left. | All. |

Batch K-backlog2 ran seven more cases on 2026-11-28 on dev435256, as `admin`, with UI Builder 30.1.12. [TEST] The summary is `notes/instance/uibt-results-K-backlog2.md`. The writes went in through the Table API and as update set XML.

| Test | Checks run | Status | Result |
|---|---|---|---|
| UIBT-107 | I, Q, R for four files; S, B, N for set C | **PASS** | The dashboard rows, a List-model action chain, an EVAM page and a theme with its logo all import as update set XML with 0 preview problems and work. A List-model action works with no payload field rows and no payload mapping row. A missing client script row fails with no message. "Enforce default parent app on creation" does not run on a commit. |
| UIBT-108 | I, Q, R | **PASS** | A broker with an empty `api_name` runs on a page that binds it by sys_id. `sys_ux_data_broker.api_name` is unique: a second broker with the same name is refused. An empty `props` saves. |
| UIBT-110 | Q, R | **PASS** | `api.emit('NAV_ITEM_SELECTED', payload)` reaches the shell with no event row, no declaration and no mapping. A custom relay needs the event row, `dispatched_events` and a screen mapping. `api.emit` never throws. |
| UIBT-111 | I, R | **PASS** | `REFRESH` fires `DATA_FETCH_INITIATED` and `DATA_FETCH_SUCCEEDED`. `EXECUTE` on a mutating transform fires `DATA_OP_SUCCEEDED` with `payload.data.output`. The "Refresh" button of UIBT-27 does send a request: `POST /api/now/v1/batch`. |
| UIBT-113 | I, Q, R, one Save | **PASS** | "Accept remote update" works. The order of the history pairs is free. After a UI Builder Save, the file must name the `update_guid` that the Save made. |
| UIBT-114 | I, Q, R | **PASS**, one harmful finding | A commit makes none of the helper rows of a form action. A commit does not compute `specificity`. An empty value emptied the action bar of incident forms until a Table API update repaired it. An update set can carry a `sys_declarative_action_group` row. |
| UIBT-119 | I, Q, R, B, S | **PASS** | In a `TRANSLATION_LITERAL` message, `${x}` and `{0}` are placeholders and show as nothing. The rule "Extract translations from UX Macroponent" rebuilds `required_translations` on every insert and update, not on a commit. |

Batch K settled 27 backlog items: 21 in full and 6 in part. It answered questions 43, 49 and 52 of section 18.12, and it extended question 9. Not done: a user without the admin role, check B for some pages, a call of a broker by API name, a wrong hash in a history pair, and a second session language.

Batch L-backlog3 ran nine more cases on 2026-11-28 on dev435256, as `admin`, with UI Builder 30.1.12. [TEST] The summary is `notes/instance/uibt-results-L-backlog3.md`. All writes went in through the Table API. The experience of the batch is "UIBM T117 L-backlog3" with the path `uibm-t117` and 34 pages.

| Test | Checks run | Status | Result |
|---|---|---|---|
| UIBT-117 | Q, R, B | **PARTIAL** | A page of a page collection loads when `sys_ux_app_route.extension_point` is set. Viewports nest. Both forms of `sys_ux_screen.parent_macroponent` work. `/<parent>/sub/<child>` is a sub-tab of the shell, not a viewport load. A route with an empty or a missing parent adds no sidebar tab. The hand-made Viewport Modal did not open. |
| UIBT-118 | Q, R, B | **PASS** | `now_medium` matches at 1280 px and below, `now_small` at 500 px and below. `reference` `macroponent` measures the page element, and `page` measures the browser window. `min-width` and an entry with no `reference` never match. |
| UIBT-121 | Q, R | **PASS** | Both URL forms of a parameter name fill the parameter. A required field under `params` does not navigate. `targetRoute` `"current"` and `multiInstField` open the target as a sub-tab. `external.url` and `navigationOptions.navigateExternal` call `window.open`. No key replaced the current tab. |
| UIBT-122 | Q, R | **PARTIAL** | The shell supplies `appId` only. `root_component_config` of the page wins over `sys_ux_screen.macroponent_config`. `session.user` has `isImpersonating` and `impersonatingUserId`. Impersonation did not run. |
| UIBT-123 | Q, R, B | **PASS** | A node value wins over the preset value. `preset.controllerDependencyMap` maps each `depKey` to a data `elementId`. `preset.disabledEventTargetIds` stops the preset handler. |
| UIBT-124 | Q, R, B | **PASS** | Nested repeaters work. The category `parent` reads the item of the outer repeater. |
| UIBT-125 | R | **PASS** | With two and three rows selected, `sysIds` is one string of sys_ids joined by commas, in row order. |
| UIBT-129 | Q, R, B | **PASS** | Order by a dot-walked field works. The aggregation count is at `output.data.GlideAggregate_Query.0.count`. `forcedViewName` changes the Glide Form. A scriptlet runs on the server with no Glide API. |
| UIBT-134 | Q, R, B | **PARTIAL** | An empty script `type` runs. `CACHE_ONLY` stops the server call of a `REFRESH`. `persistTo` `URL` writes the URL parameter `__state__`. No effect was found for `stopPropagation` and `deferred`. |

Batch L settled 48 backlog items: 28 in full and 16 in part. 4 stay open. It settled 2 extra points: the two forms of the sub-page parent, and the wrong reading of the `/sub/` URL in test UIBT-12. It answered questions 16 and 51 of section 18.12. Not done: checks I, S and F, impersonation, and the modal viewport.

Batch N-access2 ran six more cases on 2026-11-28 on dev435256, with UI Builder 30.1.12. [TEST] The summary is `notes/instance/uibt-results-N-access2.md`. The admin writes went in by Table API and by update set. The test users were real logins in a browser (`logout.do`, `login.do`), with no impersonation. A script loaded each URL in a same-origin iframe and read the title, the text and the data broker answers.

| Test | Checks run | Status | Result |
|---|---|---|---|
| UIBT-106 | R as 3 users | **PASS** | Global, a named global app, an `x_` scope (update set and Fluent) and a Fluent workspace follow one rule: the own route ACL role, else the `*` ACL (`canvas_user`). No role gives "Access Denied". A refused page still runs its data resources. |
| UIBT-112 | I, Q, R as 5 users, B read only | **PASS** | The most specific ACL name decides alone: `now.<path>.<route>`, then `now.<path>.*`, then `*`. No combining. An `x_` scope needs `x.<code>.<path>.*`; `now.<path>.*` there is ignored. UI Builder looks up only `now.<path>.*`, which explains "No roles found". |
| UIBT-109 | Q, R as 4 users, I for the condition rows | **PASS** | The variant rule: drop inactive, drop audiences the user is not in, lowest `order`, then the lowest `sys_ux_screen.sys_id`. No fitting screen gives "Access Denied". No active screen gives "Page not found". Scripted `sys_ux_screen_condition` rows on a top-level screen do nothing. |
| UIBT-115 | Q, R as 4 users | **PASS** | `roles` alone works. `role_names` wins when both are filled. Names match without regard to case. One of several audiences is enough. The link `order` is not used. `sys_ux_applicability.active` = false still filters. A list with no `sys_ux_applicability_m2m_list` row is hidden from users without `admin`. |
| UIBT-128 | I, R as admin and 4 users | **PASS** | An `execute` ACL with no role is open to all users. `acl_failure_result` turns the 403 into a 200 whose `executionResult` is the JSON. GraphQL and composite data brokers need no ACL and ignore one. A composite fails with 500 when an inner transform refuses. |
| UIBT-142 | I, Q, R as 4 users and logged out | **PASS** (`auth_routes` partly) | `sys_ux_route_permission` rows do nothing on a normal page route. The `auth_routes` keys swapped no page on the Workspace App Shell. A page is public by two rows: a `ux_route` ACL with the role `public` and a variant audience with the role `public`. |

Batch N settled 43 backlog items: 31 in full and 12 in part. 1 stays open: the meaning of the `auth_routes` values. It answered question 20 of section 18.12 and the open part of question 31. Not done: checks F and S, the scripted route ACL, conditions inside a viewport, and a public page with data resources.

Batch Q-backlog4 ran five more cases on 2026-11-28 on dev435256, as `admin`, with UI Builder 30.1.12. [TEST] The summary is `notes/instance/uibt-results-Q-backlog4.md`. The writes went in as update set XML and through the Table API. The session application stayed Global.

| Test | Checks run | Status | Result |
|---|---|---|---|
| UIBT-116 | I, Q, R, B, N | **PASS** | A named application in global scope imports by update set like the other cases. `api_name` of brokers and client script includes is unique in the database. A true Global twin is refused by the Table API (403) or dropped by a commit that still says "committed". A commit fills `api_name` of includes and audiences, not of brokers, and not `unique_name`. UI Builder shows Roles "canvas_user" for the experience. |
| UIBT-120 | I, Q, R | **PASS** | The platform refused no import and no binding for `admin`. `package_private` includes import across scopes. A `private` broker binds by sys_id from another scope. A scoped insert into a table with `create_access` = `false` returns null with no error. A row inserted by a scoped broker script lands in Global. `permissive` tracking made 7 `sys_scope_privilege` rows. |
| UIBT-126 | Q, R, N | **PASS**, two parts not run | The specificity formula is exact on insert (1, 11, 21, 22, 22, 23, 51). One `action_name`: the highest specificity wins. Layouts: the highest specificity, then the lowest `order`; one layout only. `use_layout_items_only` = `false` lets UI actions join with no link row. The flag `format_for_configurable_workspace` only makes the platform create the helper rows. |
| UIBT-127 | Q, R, N | **PARTIAL** | A token needs a model field row on the Form model. An empty implementation type shows no form button. `action.setRedirectURL(current)` opens the record; a URL text gives `NOT_FOUND`; `gs.setRedirect` leaves a redirect in the session. An unhandled event kills only its own button. Form actions do not show in Core UI. The relay field was read only. |
| UIBT-131 | I, Q | **PASS** | A `sys_update_xml` row with `action` = `DELETE` deletes the target. An imported `sys_metadata_delete` row deletes nothing. A `sys_metadata_link` row with a payload creates the wrapped `sys_ux_metrics_app` row on commit. |

Batch Q settled 42 backlog items: 31 in full and 11 in part. 2 stay open: "Upgrade Group" and the relay event name. 2 were skipped, because tests UIBT-104 and B1-18 had settled them. It answered question 27 of section 18.12 and a part of question 28. One side effect is noted for other testers: a click on "UIBM T127 Redirect G" set a session redirect, and one classic page request was sent to `/now/uibm-t50/home` once.

Batch R-backlog5 ran eight more cases on 2026-11-28 on dev435256, as `admin`, with UI Builder 30.1.12. [TEST] The summary is `notes/instance/uibt-results-R-backlog5.md`. All writes went in through the Table API. UIBT-140 (theme merge rules) was skipped: test B1-19 settled it.

| Test | Checks run | Status | Result |
|---|---|---|---|
| UIBT-137 | Q, R | **PASS in part** | 13 keys or values of shell page properties gave a visible result, and 4 gave none. Portal shell: the nav item types `email`, `phone` and `modal`, the key `alert`, and `primaryDisplay` `both` work. Workspace: `group` `bottom`, `badge.count`, `presence.status`, `show` false, `newTabMenu[].routeInfo.params` and `maxCachedPageCount` act. `alert_auto_dismiss_config` drives auto-dismiss. No effect: `fuzzyCount`, `ws_navigation_mode`, an audience in `wbApplicabilityConfigId`. |
| UIBT-138 | Q, R, N | **PASS** | A second registry for one app config: HTTP 403. A `path` with 3 parts: HTTP 403; 2 parts pass. A full path in `landing_path` lands on "Page not found". `root_macroponent` wins over `page`. `default_route_type` and `prefetch_limits` showed no effect. |
| UIBT-139 | Q, R | **PASS in part** | `sort_by` orders the EVAM cards. An empty `sort_by` gives no cards. `cardLabel` is the `aria-label` of the card. `buttonLabel` shows nowhere on a card with no action. |
| UIBT-141 | Q, R | **PASS** | An open view rule is a fallback in every configurable workspace; a linked rule beats it. A header with no link is used only in a workspace with no `headerConfigId`; the lowest `order` wins there. |
| UIBT-143 | Q, R | **PARTIAL** | A new `sys_ux_registry_m2m_category` row showed in the Workspaces menu after one page reload, twice. The Table API does not store `sys_policy`: a POST with it stores an empty row, and a PATCH changes nothing. |
| UIBT-144 | Q, R | **PASS** | Eight hand-written `EVENT` targets ran: three alert payload shapes, the loading state (blocking, non-blocking, off), event tracking and measure interaction time. `sys_uxa_event` stays at 0 rows. |
| UIBT-150 | Q, R | **PASS in part** | A dynamic route mapping redirects a list row click. A shared route opens in the target under its `alias_route`. A `sys_ux_dependent_route` row alone does nothing in the target. An inbox route opens an empty page. |
| UIBT-151 | Q, R, N | **PARTIAL** | Shortcuts: within one definition the higher `order` replaces the stock keys. One platform per write; the rule adds the other and stores the letter in upper case. A menu item cannot be inserted by Table API (403). A custom utility row did not show. `glide.login.home` was not run in batch R. Batch Y2 ran it later: the property sets the page after login, and a preference, a homepage destination rule and a guest URL win over it (Chapter 11, section 11.7.1). |

Batch R looked at 44 open points of the chapters: 15 are settled in full and 18 in part. 11 stay open. It answered question 22 of section 18.12. It changed question 47: the stale Workspaces menu could not be reproduced. Not done: checks I and F, every check as a user without admin, `glide.login.home` and `cache.do`.

**The Share learning batch (batch "P-share").** Four Share update sets were committed on dev435256 on 2026-11-28. [TEST] The summary is `notes/instance/share-import-2026-11-28.md`, and the detail is `tests/uibt/SHARE-IMPORT/result.md`. Chapter 16, section 16.4.12, has the table, the pre-check method, the refused files and the lessons. The batch finished test UIBT-105.

| File | Preview | Commit | Works on UI Builder 30.1.12 |
|---|---|---|---|
| Drawer component (CLI build, 2025) | 3 errors, all skipped | 17 of 20 rows | yes |
| Kanban page (2023) | 0 problems | 21 inserts, 1 delete of an absent row | renders and opens in the editor; the card-moved handler is hidden in the editor; no card was moved |
| Clickable Wrapper component (2023) | 0 problems | 10 rows | yes |
| Theme set (2022) | 0 problems | 23 inserts, 1 delete of an absent row | stored only; no effect |

**Read-only cases run (batch M).** Batch M-readonly ran seven backlog cases on 2026-11-28 on dev435256. It wrote nothing to the instance and opened no browser tab. Every read was `now-sdk query <table> -a pdi`. The summary is `notes/instance/uibt-results-M-readonly.md`. Each case has a folder `tests/uibt/<TEST-ID>/` with a `result.md` and the raw reads in `reads/`. All answers are [PDI], not [TEST].

| Case | Status | Open points | Yes | Partly | No | Result |
|---|---|---|---|---|---|---|
| UIBT-135 | PASS (read-only) | 32 | 21 | 10 | 1 | Node keys, layout template ids, `parFilters`, the diagnostic rules, `ext_controller_dep`, the `sys_ux_type` schemas and five script bodies are read. The layout template ids are constants in UI Builder code, not rows (4.7.4). |
| UIBT-136 | PASS (read-only) | 20 | 13 | 5 | 2 | 57 business rules and the script includes behind them are read (18.8.2). `sn_uibtk_api.Experience` writes the route ACL of Create experience through an event (15.4.2). |
| UIBT-148 | PASS (read-only) | 25 | 11 | 10 | 4 | Shell bindings, `chrome_notification_uiRoute`, the `pa_dashboards` fields, the UI policies of the action forms, the `sowformmodalv2` routes and the menu properties are read. |
| UIBT-149 | PASS (read-only) | 17 | 7 | 6 | 4 | 13 rows of the feature catalogue get their table or value. Advanced Work Assignment is not installed. No row holds `list_attributes`. |
| UIBT-145 | PARTIAL | 8 | 5 | 3 | 0 | The test scripts were not written. The runtime code gives the member lists of `api`, of both `helpers` objects and of `api.viewports`, and the eight arguments of `helpers.navigate.to` (6.5.8). |
| UIBT-130 | PARTIAL | 10 | 4 | 5 | 1 | No UI export. The 3,351 recorded `sys_update_xml` rows give the rule for the `sys_translated_text` child and for the `sys_es_latest_script` child (18.9.8). |
| UIBT-146 | PARTIAL | 7 | 3 | 4 | 0 | The test actions were not written. Shipped scripts confirm `updatedFields[0].value`, the `g_modal.confirm` options and modern syntax in scoped scripts (10.5.3, 10.10.2). |
| Total | | 119 | 64 | 43 | 12 | |

A read of a row or a script shows what is stored. It does not show a run. So a point that asks what the browser shows is "partly" or "no" here. These points stay open: [UNSURE]

| What the point needs | Points that stay open |
|---|---|
| The network tab or the DOM | Whether a normal page load uses `sys_ux_libuxf_endpoint` (2.19, 16.2.6). Where `gsft_main` sits in the DOM (2.3.3, 11.6). What `hideDelete`, `hideAddButtons` and `simpleMode` change in the editor (4.4.14). Whether the picker shows a category for Button (7.2.11). Whether the Tabs reflow rules act on the newer Contextual sidebar (7.6, "The 18 rules"). |
| A write test | The property name of the instance tools bar (11.9.7, F-WSP-291). An export of a batch (16.4.3). A change to a `sys_declarative_action_group` row made on the instance (16.2.2). All "partly" points of UIBT-145 and UIBT-146: the logging scripts, `passiveNavigation` in both positions, the unsaved-changes mark, modern syntax in a Global script. |
| Content that the instance lacks | Advanced Work Assignment tables (F-WSP-160). A major incident page (F-WSP-144). A second language for translated strings (F-EDT-404). A value of `sys_ux_list.list_attributes` (F-WSP-084). |

Batch M settled part of question 13 of section 18.12. It read all "Scripts not read" cells of section 18.8. It gave the rule for the trailing `sys_translated_text` element of section 18.9.4.

**Tests proposed from the web search.** The web search of 2026-11-28 gave 22 claims that a test on an instance can settle. [COMM] The notes are in `notes/web/unsearched-community-2026-11-28.md`. Six of these tests have a result from the two upgrade tests of 2026-11-28, UPGRADE-TEST and UPGRADE-TEST2: UIBW-01, UIBW-02, UIBW-04, UIBW-05 and UIBW-06 are done. Batch S-web-tests of 2026-11-28 ran 14 more: UIBW-03, 08, 09, 10, 11, 13 and 15 to 22. The table after this one has the results. Two tests have not run: UIBW-12 (custom component deploy, another batch) and UIBW-14 (it needs an instance-wide property). UIBW-07 has an answer for generated pages from test UIBT-109. Chapter 16, section 16.9.10, holds the reports behind the upgrade cases.

| Id | Proposed test | Settles |
|---|---|---|
| UIBW-01 | Load a portal shell page with an empty `sys_ux_page_registry.parent_app` 50 times. Count the blank loads. Do it again with a parent app. | PRB1625935 (16.9.6) |
| UIBW-02 | Edit a shipped editable page. Then update its Store app. Read `sys_upgrade_history_log` for a skipped `sys_ux_macroponent` row. Note the actions that the form offers. | The skip rule and "Resolve conflicts" (16.9.2) |
| UIBW-03 | Try to save a change to a shipped read-only page as `admin`. Note the exact refusal and the field that causes it. | Which field makes a page read-only (16.8.3) |
| UIBW-04 | Duplicate a shipped variant. Compare the two `sys_ux_macroponent` rows field by field, and their client scripts. | Whether a duplicate equals its source (16.9.3) |
| UIBW-05 | Add a Record List with a preset. Read what `composition` stores for the preset. Override one preset property and read again. | Whether the page holds all preset values or only the overrides (16.9.1) |
| UIBW-06 | After UIBW-05, update the Store app that owns the preset. Check the values that were not overridden. | Whether preset values follow an update (16.9.1) |
| UIBW-07 | Add a second active variant with a lower `order` and no audience. Check that it wins. Then set an equal `order`. | The `order` rule against a newly shipped variant (16.9.10) |
| UIBW-08 | In the component builder, add an event, map it and delete it. Search the macroponent fields for the event sys_id. Read the issues badge. | Left-over `sys_ux_event` references (4.17 rule 43) |
| UIBW-09 | Put an emoji into a Stylized text value. Open the page in the editor and at run time. Then set the emoji from a client script. | The emoji report |
| UIBW-10 | On the route that UI Builder made, set `parent_macroponent_composition_element_id` to `modalContainerViewport`. Check the page list of UI Builder 30.1.12. Then try the form with two routes. | The hidden page report |
| UIBW-11 | Add a modeless dialog to a record page. Find its placeholder node in `composition` and `layout`. Switch related-list tabs. | The modeless dialog report |
| UIBW-12 | Deploy a custom component from a scoped project. Count the `sys_ux_lib_component_prop` rows. Read the system log for "Security restricted". | The deploy that writes no property rows (chapter 12) |
| UIBW-13 | Make a workspace on a custom table with a parent that is not Task, with no `sys_ux_form_action_layout` row. Check the UI actions. Add the row and check again. | The lost UI actions after Xanadu (16.9.11) |
| UIBW-14 | Set a non-default value for `com.glide.script.interpret.short.expressions.threshold`. Open and save a page. | The HTTP 500 report of Vancouver (16.9.11) |
| UIBW-15 | Empty `sys_ux_screen.macroponent` on a test variant. Note the editor and runtime errors. Repair it by the documented steps. | The official repair steps (16.9.6) |
| UIBW-16 | Empty `sys_ux_screen.screen_type` on a test variant. Note what UI Builder shows. | The blank experience report |
| UIBW-17 | Check if the table `sys_cb_metadata` exists. Check if a new component of the component builder gets a row. | The `sys_cb_metadata` report (chapter 8, 8.7.3) |
| UIBW-18 | Place `now-record-list-connected` on a new page in UI Builder 30.1.12. Is it in the toolbox? Does the editor warn? | The maintenance-only lists (chapter 7, 7.4.9) |
| UIBW-19 | Change an `api.state` object in place and set it. Check for no new render. Check that a copy gives a new render. | The state mutation reports |
| UIBW-20 | In a scoped workspace client script, call `GlideAjax` on a scoped script include, with and without the scope prefix. | The scoped `GlideAjax` report |
| UIBW-21 | Read the runtime DOM of a list page. Look for the hidden `macroponent-<n>` element whose `component-id` ends with the controller `elementId`. | The DOM chain report |
| UIBW-22 | Deploy a component again. Clear the IndexedDB of the browser. Check that the editor then shows the new properties. | The IndexedDB cache report (chapter 12) |

**Results of the UIBW tests that ran.** The first upgrade test updated the product app `sn_sow_itsm_admin` from 9.3.1 to 9.4.2. [TEST] Chapter 16, section 16.9.14, has the full result. The second upgrade test updated `sn_cmdb_ws` from 9.3.2 to 9.7.1 and `sn_admin_center` from 6.2.1 to 6.4.5. [TEST] Chapter 16, section 16.9.15, has the full result.

| Id | State | Result |
|---|---|---|
| UIBW-01 | DONE | 0 blank loads in 51 hard reloads with an empty `parent_app`, and 0 in 51 with a parent app. Limits: `admin` only, a warm cache, one text component. The problem record PRB1625935 reports otherwise and may be out of date. |
| UIBW-02 | DONE, with one limit | The update logged the 3 customized records as `disposition` 4 (Skipped), with an empty `resolution_status`. The form offers "Resolve Conflicts" and "Revert to Base System". The new version changed no file, so "skipped and different" was not exercised there. The second test exercised it: 22 customized records all got `disposition` 4. Two `sys_ux_client_script` rows were "skipped and different", with `changed` true, `resolution_status` `not_reviewed` and the list "Skipped Changes to Review". "Revert to Base System" applies the NEW vendor state; for a file that the vendor deleted, it deleted the record. Not reached: a PAGE that is skipped and different. |
| UIBW-03 | PASS, cause proven | All 124 `sys_ux_macroponent` rows of `sn_cmdb_ws` have `sys_policy` = `read`. The Table API refuses a write as `admin`: "ACL Exception Update Failed due to security constraints". UI Builder shows "Read-only. The page definition has a protection policy." The box "Protection policy" of the variant settings reads the `sys_ux_screen` row. The other rows of the app can be changed and were skipped. Batch S proved the cause: `sys_policy` = `read` alone makes a macroponent read-only. A Global UIBM row that got the value by update set commit is refused with the same text. The classic form says "This item is read-only based on its protection policy." The Table API cannot set or clear the field; a commit can set it. Not looked at: the UI Builder banner on the test row. |
| UIBW-07 | ANSWERED for generated pages | Test UIBT-109: the lower `order` wins; at an equal `order` the lower `sys_ux_screen.sys_id` wins. Not run against a newly shipped variant. |
| UIBW-08 | PASS, fault not reproduced | A delete of a dispatched event in the component editor, then Save, removes the id from `dispatched_events`, removes the mapping that used it and deletes the `sys_ux_event` row. 0 left-over hits. The reported error text did not show, also not with a hand-made stale id. Limit: an event mapped from an outer page was not tested. The forum report may be out of date. |
| UIBW-09 | PASS | Emoji survive the Table API write, the editor stage, the runtime and `api.setState`. No Save in UI Builder was made. |
| UIBW-10 | PASS, report confirmed | A page whose only route has `modalContainerViewport` leaves the UI Builder page list; the runtime URL still renders it in the main content. A second route that differs only in this field brings the page back. |
| UIBW-11 | PASS, runtime in part | On a Standard record page the modeless dialog is a root `REPEATER` at the end of `composition` and the last item of `layout.default.items`, plus a controller and one `bundles` entry. Closed dialog: no DOM element, no extra space. The dialog was not opened. |
| UIBW-12 | PASS (batch X4) | CLI 30.2.0 never writes `sys_ux_lib_component_prop`: 0 rows after 11 deploys, and the table name is not in the bundle. No "Security restricted" line in `syslog`. The forum symptom showed in another form: a non-admin deploy writes empty `sys_ux_lib_component_attr` rows (test UIBT-156). |
| UIBW-13 | PARTIAL, fault not seen | A custom non-Task table with no `sys_ux_form_action_layout` row shows Save on a new-record form in a workspace. With a layout row the platform links 5 actions by itself; the visible bar is the same. Limits: a new-record form only, no upgrade in between. The reports may be out of date. |
| UIBW-14 | NOT RUN | It needs a change of an instance-wide property. |
| UIBW-15 | PASS | An empty `sys_ux_screen.macroponent`: runtime "Page not found"; the builder still lists the page; the editor says "Can't edit. There is an unknown issue." and writes nothing. Repair: set the reference again. |
| UIBW-16 | PASS, report not reproduced | An empty `sys_ux_screen.screen_type`: runtime "Page not found"; the builder lists the page with "(0)" variants. The experience is not blank on 30.1.12. The report may be out of date. |
| UIBW-17 | PASS | `sys_cb_metadata` exists with 25 shipped rows, newest 2025-09-02. A component made today gets no row there; it gets a `sys_uib_toolbox_component` row. The editor URL holds the macroponent sys_id. |
| UIBW-18 | PASS | The old "List" (`now-record-list-connected`) is `internal_component` = true, so it is not in the toolbox. A hand-made node renders at runtime and opens in the editor with no warning at page level. The node panel was not opened. |
| UIBW-19 | PASS | `api.state.obj` is the live, unfrozen object. `setState` with the same changed object gives no new render. A spread copy renders at once. |
| UIBW-20 | PASS in the same scope | A client script of scope `x_906694_tt10` reaches the scoped script include with and without the scope prefix. The cross-scope case is open. Only `admin` ran it. |
| UIBW-21 | PASS, read only | Each `CONTROLLER` of `data` is a child `macroponent-<sys_id>` element of the page with `component-id` `<page id>-<elementId>`. The list controller has `display: none`; the record controller has size 0. |
| UIBW-22 | PASS, read only | UI Builder keeps its cache in the IndexedDB database `UIB` (35 stores named `<NAME>_CACHED`). The shell uses `POLARIS_CACHE`. Nothing was cleared. |
| UIBT-F1 | PASS | A settings Save does not touch an `m2m_app_config_theme` row that holds a theme. The delete and insert of test B1-16 is for a row with an empty `theme`. |
| UIBT-F2 | PASS | A commit applies no default on `sys_security_acl`. `decision_type` becomes `allow` about 10 seconds later, through the script action "Update ACL default decision_type". `sys_app.license_model` was not looked into. |
| UIBT-F3 | PASS | "No roles found" right after Create > Experience in Global is a timing effect: the builder writes the ACL pair 8 to 11 seconds after the registry row, and the Roles field is read once. |
| UIBW-04 | DONE for two pages | "Duplicate" made a screen, a macroponent, 5 client scripts and a test values row in the session scope. Only ids, names, scope and the client script ids inside the JSON differ. The copy keeps `order` 0. Data resources are not copied. The second page gave 15 rows: also one `sys_ux_event` row and the audience link row `sys_ux_applicability_m2m_screen`. No hook notice showed. After the update the source had changed (`composition` 478,715 to 406,793 characters, one client script deleted). The duplicate changed in no field and has no log row. A page with add-on event mappings was not tested. |
| UIBW-05 | DONE | The page stores `preset.id`, `preset.controllerElementId` and only the overridden value. The first test used a Heading preset, not a Record List. The second test read 6 more presets and their pages: the same storage. |
| UIBW-06 | DONE at the storage level and in UI Builder | The update of `sn_cmdb_ws` changed 6 shipped `sys_ux_component_preset` rows and deleted 1. The pages store only `preset.id`. UI Builder shows the new preset value on a page whose own row did not change. Overridden values stayed. So presets DO follow an update for values that the customer did not override. Limits: not opened at run time; no page overrode a value that the vendor changed. |

The upgrade tests that are still open come first in value: UIBW-07 against a newly shipped variant, UIBW-13 with an upgrade in between, and a page that is "skipped and different". The second upgrade test ran on dev435256 (Chapter 16, section 16.9.15). [TEST] The app `sn_oe_sfs` (9.0.7 to 9.2.0, 104 editable pages) is kept for a next round. [PDI]

### 18.13.13 The construct tests of prompt v1.0

The tests ran on 2026-11-29 on dev435256, with UI Builder 30.1.12 and now-sdk 4.14.3, as `admin`. [TEST] A model read only the prompt `prompt/ui_builder_prompt_v1.0.md` and wrote an answer for each test: an update set file (path A) or a Fluent project (path C). A tester applied each answer exactly as it says and ran the checks of section 18.13.2. A run passes only with no hand fix. The summary is `tests/prompt-v1/RESULTS.md`. The list of prompt problems is `tests/prompt-v1/PROMPT-ISSUES.md`. The detail of each run is in `tests/prompt-v1/T<n>/<path>/result.md`.

| Test | Path A | Path C | Cause of a failure |
|---|---|---|---|
| T1 Hello page | PASS | PASS | |
| T2 Counter | PASS | PASS | |
| T3 Incident list and detail | FAIL | FAIL | `repeatWith` in `propertyValues` (item 139) |
| T4 Create form in a modal | FAIL | FAIL | no `version` in `overrides.layout` (item 138) |
| T5 Responsive cards | FAIL | FAIL | item 138; cards squashed in the column (item 140) |
| T6 Tabs and a sub-page | FAIL | FAIL | item 138 |
| T7 Workspace | FAIL | PASS | the record page export (item 147) |
| T8 Form button | FAIL | FAIL | item 147; Fluent build traps (items 143 and 144) |
| T9 Theme for one experience | FAIL | FAIL | wrong header hook on a portal page (item 145) |
| T10 Access | PASS | PARTIAL | the test plan gave both paths one role name (items 141 and 142) |
| T11 Change an existing page | PASS | PASS | |
| T12 Global, named, scoped and Fluent | PASS, PASS, PASS | PASS | |

There were 25 runs: 12 passed, 1 was partial and 12 failed. Every failed run worked after the recorded hand fixes. So each failure points to one rule. Items 138 to 147 of section 18.11 and points 176 to 190 of section 18.14 hold those rules. The checks by impersonation of tests T10 and T12 all passed (Chapter 15, section 15.4.13). The platform shell theme was checked before and after test T9 and did not change.

The same runs confirmed many guessed parts of the answers. [TEST] Examples are a relay `sys_ux_event` row with ten props and its screen mapping to `sn_canvas_core.MODAL_SELECTED`; Tabs `items` with `local` entries and the slot named by the tab id; a headless viewport loaded on `MACROPONENT_READY` inside a tab that is not selected; the new record number of a mutating transform broker in `event.payload.data.output` of `DATA_OP_SUCCEEDED`; a cross-scope broker write from an `x_` app to the Global table `incident` as `admin`; a second import with `update_guid_history` that names the current local version (Collisions 0); and an audience with only `role_names` filled. The detail is in `tests/prompt-v1/results-T4-T6.md` and `tests/prompt-v1/results-T11.md`.

### 18.13.14 The reruns with prompt v1.1

The 13 runs that failed with prompt v1.0 ran again on 2026-11-29, with prompt v1.1 and new names (UIBM Q instead of UIBM P), on the same PDI and in the same way. [TEST] The summary is in `tests/prompt-v1.1/RESULTS.md`.

| Test | v1.0 | v1.1 update set path | v1.1 Fluent path |
|---|---|---|---|
| T3 Incident list and detail | FAIL, FAIL | PASS | PASS |
| T4 Create form in a modal | FAIL, FAIL | PASS | FAIL: helper function before `handler` (item 148) |
| T5 Responsive cards | FAIL, FAIL | PASS | PASS |
| T6 Tabs and a sub-page | FAIL, FAIL | PASS | PASS |
| T7 Workspace | FAIL, PASS | PASS | not rerun |
| T8 Form button | FAIL, FAIL | PASS | PASS |
| T9 Theme for one experience | FAIL, FAIL | PASS | PASS |

So 12 of 13 reruns passed with no hand fix, and every v1.0 fix held on the instance. The reruns proved these new facts. [TEST]

- The editor URL needs the `sys_ux_app_route` sys_id in its middle part (item 149, Chapter 17a).
- Code outside `function handler` silences a client script (item 148, Chapter 6, section 6.3.1).
- The Tabs component mounts only the selected tab (Chapter 7, section 7.13).
- Cards with no `flex` keep their height on a phone; in the row they have content widths (Chapter 7, section 7.6.7).
- `upload.do` needs `sysparm_target=sys_remote_update_set` (Chapter 16).
- `sys_ux_event` holds its name in `event_name` (Chapter 6, section 6.8.3).
- A cross-scope insert into `incident` worked with `sys_db_object.access` empty (Chapter 14).
- Both forms of the modal open and close work; a workspace works with no list menu; the experience overview shows "No roles found" for an `x.<code>.<path>.*` ACL (Chapters 7, 9 and 14).

### 18.13.15 The reruns with prompt v1.2 to v1.9

Each new version of the prompt ran the construct tests again, with new names and in the same way. [TEST] Each version has a file `tests/prompt-v1.<n>/RESULTS.md`.

| Prompt | Date | Runs | Passed | Note |
|---|---|---|---|---|
| v1.2 | 2026-11-29 | 26 | 26 | First full pass of T1 to T12 on both paths. |
| v1.3 | 2026-11-30 | 27 | 27 | |
| v1.4 | 2026-11-30 | 28 | 28 | One new case: the scope name is taken. |
| v1.5 | 2026-11-30 | 29 | 29 | One more new case: only the app name is taken. |
| v1.6 | 2026-11-30 | 29 | 29 | |
| v1.7 | 2026-11-30 | 29 | 29 | |
| v1.8 | 2026-11-30 | 29 | 27 | T4 failed on both paths: an empty Save after a good Save made a second incident (Chapter 7). |
| v1.9 | 2026-11-30 | 29 | 29 | T4 passed a stricter check of four steps. |

No passing run had a hand fix. The checks by impersonation passed in every version. Check S, a Save in the editor, was not run on most of these runs.

### 18.13.16 Two proofs that UI Builder pages can be a game, and prompt v1.10

A game asks more of a page than a form does. It has a clock, many quick presses, state that changes all the time, windows that open by themselves, and a user who leaves in the middle. On 2026-12-24 two proofs ran on dev435256, with UI Builder 30.1.12 and SDK 4.14.3, in desktop Chrome. [TEST] They answer two different questions.

| | Proof 1: test OPS-1 | Proof 2: tests PV110-T13 and PV110-T14 |
|---|---|---|
| Question | Can a whole app of UI Builder pages be a real game? | Can a fresh model write a small game from the prompt alone? |
| Size | 16 pages: 12 routes and 4 sub-pages, and a second experience "Wallboard" | 2 pages each |
| Made with | Prompt v1.9, own build tools, a probe app and tests, with several rounds of fixes | The first draft of prompt v1.10 and its tools, one answer each, no hand fix |
| Write path | Fluent (path C) | T13: Fluent (path C). T14: update set in Global (path A). |
| Answer | Yes | Yes, on both paths |

**Proof 1: the app Ops Floor (test OPS-1).** The app has the scope `x_906694_opsfloor`. Its start page is `/x/906694/ops-floor/play`. It is public with all its sources: [github.com/talbert/ops-floor](https://github.com/talbert/ops-floor). The player presses twelve squares in two games: one tests memory, one tests speed. Around the games stand a lobby, a score page with charts, a logbook, record pages, a debrief, a review, a search page and a page for leads. The page that anybody can play with no instance is an older version of the game in one HTML file. It is not the UI Builder form.

The instance holds 42 `sys_ux_macroponent` rows and 42 `sys_ux_screen` rows of the app. [PDI] That is more than 16, because variants, copies for a second parent and the pages of the page collections each have a row. A build of the source writes 862 record files.

| What was measured | Result |
|---|---|
| A full speed game, played by a script | 171 presses, 46,629 points, saved. A second run: 180 presses, 48,129 points. [TEST] |
| A full memory game | 965 points, saved. [TEST] |
| From the press to the change on the screen | 24 to 25 ms in the middle, 37 ms at most. [TEST] |
| Writes to client state in a repeater of 12 squares | 600 of 600 on the screen within 50 ms. Median 10 ms, longest 22 ms. [TEST] |
| Ten timers | 1 to 3 ms late. Twenty timers were cleared, and none of them fired. [TEST] |
| A user with only the player role | Played both games and saved. The page for leads refused the user (Chapter 15, section 15.4.14). [TEST] |
| A second row with the same unique key | Refused by the table. [TEST] |

Not tested: a phone, touch, a held key, a screen reader, sound by ear, Windows, and a save of a shift plan. [UNSURE] The dark colours were only painted into the page, not set for a user.

The first plays found many faults that no build and no read-back had shown. The list is a work file that is not published. Items 150 to 163 of section 18.11 are the ones about the platform. The lesson for a tester: play the page. Rows that read back right can still be a white page.

**Proof 2: the two small games (tests PV110-T13 and PV110-T14).** Both requests asked for the same game in plain words. Nine squares stand in a grid and one is lit. A press on it gives a point, and a wrong press takes one. The game lasts 30 seconds and stops while the player is on another page. T13 also saves each score and shows the best five in a list and a bar chart. The model got only the prompt, its tools and the request. A tester applied each answer exactly as written and played it as `admin`. The result file is `tests/prompt-v1.10/results-T13-T14.md`.

| Check | T13, `/x/906694/uibm-k20/` | T14, `/now/uibm-k21/` |
|---|---|---|
| Build or import | 38 files, nothing deleted, clean install | 19 rows, 0 preview problems |
| Read-back | No missing row and no changed field | The same |
| Opens at the first try | Yes | Yes |
| Points | One per lit square, one less for a wrong one, never under zero | The same |
| Clock | One second per second | Steps of 996 to 1003 ms |
| Start pressed again in a game | Nothing happens | Nothing happens |
| Leave for 5 to 15 seconds and come back | Goes on from the same second, points and square | The same |
| End | One window with the right points. Play again starts a new game. A second run of T13 found a fault here (see below). | The same, in two games |
| Saved scores | One row for each game. The list and the bar chart showed the new score with no reload. | Not asked for |

Both passed. [TEST] Not tried in T13: a press before Start and a press after the end. In T14 neither did anything. [TEST]

Four small problems showed up. One command in the T13 answer had no `-q`, and the SDK refused it. The chart of T13 stayed empty until a storage error of the test browser was caught (item 162). The end window of T13 has a small scroll bar. A check of `syslog` found a row of another app, because the query did not name its own app.

New facts from these two games stand in the chapters: a modal opened by a timer (Chapter 6, section 6.11.4), a colour for each repeater item (Chapter 5), a chart that reads again when its filter changes (Chapter 5), pages that stay in the first tab (Chapter 3, section 3.15), and a table beside the page rows in one Fluent project (Chapter 13, section 13.10.5).

Two more games of the same day stand in section 18.13.17.

**The state of prompt v1.10.** The file is `prompt/ui_builder_prompt_v1.10.md`, dated 2026-12-25. It has 546 rules, 130 of them critical. Against v1.9, 39 rules are new and 64 changed. It has 113 patterns, and the checks of the tool `check_page.py` go up to CP58. A new section shows a complete small page, and a new appendix gives the inside of JSON properties.

- The first two small games used the first draft. The two full rounds below came after the review fixes.
- **Round 1.** [TEST] 28 runs of T1 to T12 and a second run of T13 took place on 2026-12-24. 26 of the 29 passed with no hand fix. Three are partial:
  - **T4 on both paths.** The strict check of four steps passed. But a user who typed text in the required field, deleted it and pressed Save got a new incident with the deleted text (item 184 of section 18.11).
  - **The second run of T13.** After Play again, a game that ended with 0 points showed the points of an earlier game in its end window (item 185). The page and the saved row were right.
- A probe on 2026-12-25 (test PV110-PROBE) found the cause of both faults and a form that stops each one (items 184 and 185). [TEST]
- **Round 2.** [TEST] On 2026-12-25 the corrected prompt wrote all 14 tests again, 30 runs with new names and stricter checks. All 30 passed with no hand fix. T4 no longer saves deleted text. The two small games were played 17 times, and the end window was right each time.
- After round 2, 37 small word edits went in. The tests of the tools ran again after them. The page tests did not.
- The checks with other users by impersonation gave the expected access in both rounds (`tests/prompt-v1.10/results-N.md` and `round-2/results-N.md`). [TEST]
- Still open in the prompt: a sub-page in a modal through two targets (read in code and in stock pages, not seen in a browser), a viewport that loads on a click on its tab, and check S on the Fluent path. [UNSURE]

### 18.13.17 Two more games: tests PONDLIGHT and AD2027

Two more native games ran on dev435256 on 2026-12-24, in desktop Chrome, with UI Builder 30.1.12. [TEST PONDLIGHT] [TEST AD2027] Each is a scoped app from the Fluent SDK, with its page rows as `Record()` calls. Both were built with several rounds of fixes. So they show what the platform can do. They do not test the prompt.

| | PONDLIGHT | AD2027 |
|---|---|---|
| The game | "Pondlight": a calm music game that never stands still. One push moves everybody. | "2027 AD": a turn-based game on a board of 11 by 9 squares |
| Address | `/x/906694/pondlight` | `/x/906694/ad2027` |
| Size | 1 page, 4 includes, 1 own table | 2 pages, 7 includes, 4 own tables, and a probe page |
| Shell | UXR Base Experience Shell under Unified Navigation: platform header, no tabs, no side menu | Portal App Shell with an empty `parent_app` and an own dark theme |
| How the user acts | Press areas made from the Animation component, and letter keys through a hidden Input URL | 99 Card Base Containers in one repeater |
| Sound | WAV files that the page script makes, six Audio players | WAV files as `data:` addresses, three Audio players |

| What was measured | Result |
|---|---|
| PONDLIGHT: 26 layers, one state write every 50 ms | 120 frames a second. In 9,681 frames, 99 percent took 17 ms or less, and one more than 50 ms. [TEST PONDLIGHT] |
| PONDLIGHT: from the press to the change on the screen | 18 to 49 ms [TEST PONDLIGHT] |
| PONDLIGHT: the server plays a game of 1,997 steps again | 611 ms [TEST PONDLIGHT] |
| AD2027: a press that changes 2 of 99 cards | 18 ms in the middle, 34 ms at most, 40 presses by a script [TEST AD2027] |
| AD2027: a press in the real game, the whole view in one state value | 17 ms in the middle, 29 ms or less for 95 of 100, 66 ms at most, 237 presses by a script [TEST AD2027] |

Where the facts stand:

- The shell with no tabs, and links in the portal header: Chapter 3, sections 3.4 and 3.15
- The id `root`: Chapter 4, section 4.4.3
- A page that moves, includes that use includes, letter keys: Chapter 6, sections 6.5.2, 6.7 and 6.19.11
- Pictures in Stylized text, sound, press areas, cards, windows on a phone, popovers: Chapter 7, sections 7.4, 7.6.8, 7.7.4, 7.8, 7.11, 7.14.5 and 7.14.6
- A dark theme, and a new file for a theme asset: Chapter 11, sections 11.13.6 and 11.13.7
- Data rows and rights in the package: Chapter 13, section 13.10.5
- A save that cannot be faked: Chapter 15, section 15.4.15
- The 403 page after the end of a sign-in, and a script that asks for the rights of another user: Chapter 15, sections 15.10.2 and 15.13
- The 500 at the first change of page: Chapter 2, section 2.19
- Hidden messages of a page: Chapter 16, section 16.14.2

Not tested: Safari, Firefox, a real phone, a real finger, a screen reader, PONDLIGHT with a user who is not an admin, and the sound by ear. All speeds are from desktop Chrome. The speeds of AD2027 are from one fast computer. [UNSURE]

## 18.14 Notes for the prompt

These points follow from the sections above. Most are proposals. Points 72 to 75 and 78 to 83 are upgrade-safety notes for generated pages. They rest on official documents and reports. [DOC] [COMM] Our upgrade test of 2026-11-28 now confirms points 73 and 78 in part (Chapter 16, section 16.9.14). [TEST] Points 84 to 99 come from batches K and L and from that upgrade test. They are tested rules. [TEST] Points 100 to 112 come from batch N-access2 and from the second upgrade test (Chapter 16, section 16.9.15). They are tested rules too. [TEST] Points 14 to 19 come from the import tests and are tested rules. [TEST] Points 20 to 28 come from the test run of 2026-11-27 and are tested rules too. [TEST] Points 41 to 53 come from the interactive sweeps S2 and S3 of 2026-11-28. They say what UI Builder 30.1.12 writes on Save; no runtime check ran. [TEST] Points 54 to 59 come from the sweep S4-settings, which ran three runtime checks: the side navigation, the header search and the action button. [TEST] Points 60 to 63 come from the toolbox sweep B1-06, which ran no runtime check. [TEST] Points 64 to 71 come from batch J-backlog1, with runtime and editor checks as `admin`. [TEST] Points 72 to 75 are upgrade rules. They come from one read of the upgrade history [PDI] and from reports and documents that we did not test [COMM] [DOC]. Points 76 and 77 come from batch O-fluent2. [TEST] Those tests ran on UI Builder 30.1.12, and only `admin` opened the pages. Points 29 to 32 come from batch F-access of 2026-11-28, where users without the admin role opened pages. [TEST] Points 33 to 36 come from batch G-workspace2 of 2026-11-28, where only `admin` opened the pages. [TEST] Points 37 to 40 come from batch H-shell-themes of 2026-11-28, also as `admin` only. [TEST] Point 25 has the result of the save conflict test with two browser sessions. [TEST] Points 137 to 154 come from batch S-web-tests and from the click sweeps T1 and T2 of 2026-11-28. [TEST] The sweep points say what UI Builder 30.1.12 writes; a runtime check ran only where the point says so. Points 54 and 136 were changed after the follow-up tests UIBT-F1 and UIBT-F2. Points 155 to 160 come from test UIBT-226, the read-back of five Fluent installs. They are tested rules; no browser ran. [TEST] Points 170 to 175 come from batches X2-backlog6 and X3-clicks of 2026-11-28. Points 170 and 174 say what UI Builder 30.1.12 writes; points 171, 172, 173 and 175 rest on runtime or form checks. [TEST]

The prompt has one main job: page content. The model must write the five JSON fields of the page row from a description in words (section 18.1.1). Every point below supports that job. Points 1 to 3 give the model what it needs to write the JSON. Points 4 to 7 and 10 to 12 keep the JSON and the rows around it in agreement. Points 8, 9 and 13 are about the use of the output.

1. **Give the model the constants.** The table of section 18.5 belongs in the prompt, with a component catalogue beside it. Use Appendix E as the component catalogue (point 60). [TEST]
2. **Make the model plan ids first.** It lists every new record with its sys_id before it writes any row. Then cross-references are a lookup.
3. **Give one complete page as a pattern.** Set C is that pattern. Test UIBT-23 passed for it on dev435256 (section 18.6.3). [TEST] It also works as an update set file with the route ACL pair (test UIBT-23-XML) and as a Fluent app (test UIBT-80). [TEST] Access by a user who is not an admin stays untested. [UNSURE] The page of Chapter 4, section 4.19 is a second proven pattern (test UIBT-100). [TEST]
4. **State the paired writes as rules.** Script and page. Broker and ACL. Relay event, `dispatched_events`, target and screen mapping. Payload definition, field rows and mapping rows. Route and screen with the same parents. For a nested page the route must name the parent page and its viewport. The screen can name the parent page or the shell: both work (test UIBT-117). Write the parent page, as UI Builder does. [TEST] On the Table API path the platform makes the field rows and mapping rows (point 20).
5. **State what the platform will not do.** The lists of section 18.8 become "you must also write" rules. These rules depend on the write path (point 20).
6. **Ask for the scope case at the start.** One answer fixes ten values of section 18.10.
7. **Ask for a self-check at the end.** Every sys_id in JSON is in the file or in the constants. Every `element_id` in a layout has a node. Every element id is unique. Every JSON field parses.
8. **Prefer new variants to edits.** For a shipped page, write a new variant with a lower order. Shipped pages are read-only, and a new variant survives an upgrade. [VID jK1PO0mlar4 44:25] [VID 7TOdfHdpLUg 3:20] Points 72 to 75 add the upgrade rules for a generated page.
9. **Tell the user the after-import steps.** Select the application in UI Builder before an edit. To check a page only, open the editor by URL instead: the page opens read-only, and the current application of the session does not change (prompt v1.0 tests, point 185). [TEST] Reload the page when actions or mappings do not show. Test B1-18 needed no cache flush: the action, the layout changes and the mapping were live at the next page load. [TEST] Two videos flush the cache for this. Log in again for the Workspaces menu. The menu of a running session does not show a new entry (test UIBT-11). [TEST]
10. **State the direction of each `order` field.** For variants, a matching condition comes first, and then low means first. [TEST] High means wins for theme styles (`m2m_theme_style.order`). Low means wins for `m2m_app_theme.order` and `m2m_app_config_theme.order` (tests UIBT-61, UIBT-63 and B1-19). [TEST] The table of section 18.7.9 belongs in the prompt.
11. **Make the self-check walk the whole tree.** Child nodes stand in `overrides.composition`, not at the top level (section 18.6.3). The check of point 7 must visit every level.
12. **Fix the responsive choice at the start.** A page with `layout.queries` needs the matching keys in `sys_ux_macroponent.form_factors`. A value of the type `CLIENT_RESPONSIVE_QUERY` needs them too (section 18.6.2). The model decides this before it writes the first node.
13. **Name what the model must not write.** The rows of section 18.6.8 are not part of a new page. The model must also never tell a user to run a component deploy with `--force` in a scope that holds pages (section 18.3.6).
14. **Always write `"version": "3.1.0"` in `layout`.** This means every layout object: the page `layout` and each `overrides.layout` of a Container, modal or other parent (point 176). Also write `"flex-direction": "column"` on `layout.default` when the content must stack. Never leave `layout` empty.
15. **Write `elementLabel` on every node.** The node itself needs only `elementId`, `definition` and the properties that differ from the default.
16. **Write what the builder writes, so that the first Save changes nothing.** Sort the keys of each object by name. Write `"preset": null` on each node. Write `[]` in `data`, `state_properties`, `bundles` and `sys_ux_screen.event_mappings`. Write `{}` in `internal_event_mappings`. Write `"code": ""` in each `required_translations` entry. None of this is needed to run. One change stays: a node that a person selects in the editor gets its default property values on the next Save (test UIBT-32). [TEST]
17. **Write `api_name` and `unique_name`.** A commit does not fill them. A Fluent install does not fill them either, but it keeps the values that the source writes (tests UIBT-81 and UIBT-82). [TEST] This holds for `sys_ux_client_script_include.api_name` too. A read shows a value there, but it is calculated and not stored (test UIBT-226). [TEST]
18. **Validate every JSON field before writing the file.** Preview and commit accept broken JSON with no message. The user sees only "No content available."
19. **Keep the wrapper simple.** `payload_hash`, `update_guid`, row order and empty elements do not matter to the import. Leave out the `sys_uib_screen_test_values` row. This holds for a first import only. Point 22 gives the rule for a second import.
20. **Choose the write path first, and write the row set for that path.** The three paths need different rows (section 18.8.1). [TEST]
    - **Update set XML.** No business rule fills a field. Write every R field and every helper row: the payload field rows, the payload mapping row, the `sys_ux_form_action` row and the `sys_ux_form_action_layout_item` row. The route ACL pair comes in with the commit, with no elevated role.
    - **Table API.** The business rules run. The platform makes those four kinds of helper rows itself. Do not write them, or they are doubled. The platform also fills `unique_name` and builds `required_translations` again. The Table API refuses the route ACL pair with HTTP 403. A POST for a sys_id that exists fails with HTTP 403. Use PATCH for an update.
    - **Fluent.** The install runs no business rule (test UIBT-226). Write every R field in the source. Write `specificity` and every helper row of an action yourself: the `sys_ux_form_action` row, the `sys_ux_form_action_layout_item` row and the link row. The install applies dictionary defaults, so a left-out D field gets its default. After each install, read `syslog` for "Duplicate entry": a dropped row gives no message in the install log. Fix each sys_id with a 32-character hexadecimal `Now.ID` key, so that JSON can name the row. Use the sys_id string, not a `Record()` constant, in `Acl({dataBroker: ...})`. Never copy `keys.ts` from another project.
21. **Write the full `required_translations` list for update set XML and for Fluent.** List every `TRANSLATION_LITERAL` message of the page, each with `"code": ""`. On those two paths nothing builds the list. On the Table API path the platform builds the list again, whatever the generator sent (test UIBT-40). [TEST]
22. **Keep the `update_guid` and the `payload_hash` of every row that the transpiler wrote.** A second import of a changed row needs them. Write `update_guid_history` as `<new guid>:<new hash>,<old guid>:<old hash>`. Without it the preview gives the error "Found a local update that is newer than this one" (test UIBT-00e). [TEST] Fresh sys_ids for each file avoid the case.
23. **Write node `styles` in the form `{"default":{...}}`.** A flat CSS map works at runtime, but UI Builder 30.1.12 does not show it on the stage or in the Styles panel (test UIBT-41). [TEST]
24. **Compare parsed JSON, never text.** A Table API write stores each JSON field again with sorted keys and an indent of four spaces. It also does this to fields that a PATCH did not send. The self-check and every later compare must parse both sides first. [TEST]
25. **Do not write while a person edits the page in UI Builder.** The editor's next Save overwrites a row write that was made behind it (section 18.11, item 22). [VID 5c1Jn3ZhxgI 16:35] Our save conflict test proved it: three Table API writes by a second user were lost, with no message (section 16.10.2). [TEST] UI Builder does have a conflict check, but it covers only saves that another user makes inside UI Builder. Such a save gives the other editor a red banner and the dialog "Overwrite with your changes?". A Table API write gives no banner and no dialog. [TEST] So the generator cannot rely on that check. Opening a page in UI Builder writes nothing, so a read is safe (more than 35 generated pages). [TEST] Tell the user to close the editor tab before a write, and to reload UI Builder after it.
26. **Use the tested forms for workspace rows.** Write a `sys_ui_view.name` in the page property `view`. Give a declarative form button a `sys_ux_form_action_layout` row for its table and a link row. Join a UXF client action to its page event with an add-on event mapping; `action_key` ties nothing. Put a sidebar tab route only on a record page that has the viewport `contextual_sidebar`. Do not promise a visible result from a workspace theme inside the Unified Navigation shell; point 33 gives the rule (tests UIBT-54, UIBT-56, UIBT-57, UIBT-62, UIBT-64). [TEST]
27. **Use the tested value forms.** `LEN` counts array items; use the address path `["name","length"]` for a string length. A row field of Look Up Records is `[<data resource id>,"results",<index>,"<field>","displayValue"]`. Add a `REFRESH` after an `EXECUTE` when a count must change. An optional URL parameter is `/params/<name>/<value>` (tests UIBT-05, UIBT-25, UIBT-26, UIBT-29). [TEST]
28. **State the limits of the proof in the prompt.** The rules are tested on UI Builder 30.1.12 on one PDI. Users without the admin role opened only five generated experiences (tests UIBT-07, UIBT-09 and UIBT-27). Access by such a user is untested for every other generated page. [UNSURE]
29. **Decide the route access for every generated experience.** A generated page with no route ACL pair is not open to all logged-in users. It relies on the two `ux_route` ACLs named `*`, so each user needs `canvas_user` or one of three App Engine Studio roles. To limit the page to other roles, write the pair `now.<path>.*` with those roles. A specific ACL wins over `*`. The roles can travel in the same update set (test UIBT-09). [TEST] A hand-made experience must bring its own route ACL. Only Create > Experience in UI Builder writes the ACL `now.<path>.*` with `canvas_user`. The create page dialog writes no ACL (tests B1-16 and UIBS-03). [TEST]
30. **Do not read a refusal from the HTTP status.** A refused page answers HTTP 200. Check for the title "Access Denied" and the text "Security constraints prevent access to requested page". In the Portal App Shell, check for the line "403: You do not have permissions to access this page." (test PV110-T9). A refused broker answers status 403 inside an HTTP 200 multipart body, and its output is empty (tests UIBT-09 and UIBT-27). [TEST]
31. **Give every transform broker an ACL with the operation `execute`.** `admin` needs it too. No ACL fails for everyone. The operation `read` fails for everyone (test UIBT-27). [TEST]
32. **For a variant by role, write three things.** Write a `sys_ux_applicability` row with `role_names`. Write one `sys_ux_applicability_m2m_screen` row. Give the audience variant a lower `sys_ux_screen.order` than the fallback. Tell the user that `admin` gets the audience variant too (test UIBT-07). [TEST]
33. **Tie the theme to the parent app.** The instance serves the theme of `sys_ux_page_registry.parent_app`. A theme from `m2m_app_config_theme` and its logo show only when `parent_app` is empty and the page is served alone. In the test that was a Portal App Shell experience. Inside the Unified Navigation shell the shell theme wins, and no cache flush changes that. Always send `parent_app` on an insert. An insert with no value gets the UXR Base Unified App, and the page then has no styles. Choose the shell first: `root_macroponent` cannot change after the insert (tests UIBT-62 and UIBT-63). [TEST]
34. **For a dashboard on the home page, write a visibility row.** Write `par_dashboard`, `par_dashboard_tab`, `par_dashboard_canvas`, the `par_dashboard_widget` rows, `par_dashboard_visibility` and `par_dashboard_permission`. One `par_dashboard_visibility` row with `experience` = the registry row is enough. Write no literal on the home page. To pick one dashboard on another route, write the prop `sysId` in `sys_ux_screen.macroponent_config`. Leave `par_dashboard_canvas.layout` empty (test UIBT-55). [TEST]
35. **Follow the list action rules.** For a UXF client action on a list, use the tokens `{{table}}` and `{{sysIds}}`. Set `source_element_id` to the `elementId` of the List component. Give the List component the property `actionConfigId`. Put the list on a generated page. The platform list page has no mapping, so the button does nothing there (test UIBT-58b). [TEST]
36. **For an EVAM card list, write seven rows and bind the whole output.** Filter rows and action rows are optional. Bind the Data set `data` property to the output `compositeDataViews`. Add `cardLabel` and `buttonLabel` to the view template, or the insert gives two warnings (test UIBT-65). [TEST]
37. **Apply a shell theme with one `m2m_app_theme` row.** Set `ux_app` = `c86a62e2c7022010099a308dc7c26022`, `theme` and `order`. The row with the lowest `order` is the default theme for all users and the first tile in Preferences > Theme. Do not use the property `glide.ui.polaris.theme.custom`; it did nothing. Tell the user that the change shows on the next navigation, with no login and no reload (test UIBT-61). [TEST]
38. **Do not switch a user's theme with a preference row.** The running session does not read a `sys_user_preference` row that the Table API wrote. The preference `glide.ui.polaris.theme` also works only for a published theme. Tell the user to choose the theme in Preferences > Theme, or change the default with `m2m_app_theme.order` (test UIBT-61). [TEST]
39. **For a new variant, write two rows.** Write a `sys_ux_style` row with `type` = `variant` and an `m2m_theme_style` row to a published theme. The variant then shows as a swatch on the tile of that theme. `base` seeds are enough; the server makes the numbered shades (test UIBT-60). [TEST]
40. **Give an override style a higher `m2m_theme_style.order`, and never rely on a tie.** The highest value wins for each hook, and the styles merge hook by hook. For `m2m_app_config_theme` the direction is the opposite: the row with the lowest `order` gives the whole theme, with no merge. Write one such row for each experience (tests B1-19 and UIBT-63). [TEST]
41. **Write the builder's 10 target keys.** Write `broker`, `clientScript`, `clientTransformScript`, `conditional`, `declarativeAction`, `event`, `interaction`, `operation`, `targetId` and `type` on every target. Fill one handler key and write `null` in the others. Write `clientTransformScript` as `""` for a payload that is not a script (test B1-07). [TEST]
42. **Decide relay or direct from the scope of the event.** An event of `sn_uxf` or `sn_uxf_page` gets a direct target. An event of `sn_canvas_core`, `polaris_app_shell` or `sn_app_shell_aw` gets three things. The first is a `sys_ux_event` relay row with its sys_id in `dispatched_events`. The second is a target that names the relay. The third is a mapping in `sys_ux_screen.event_mappings`. Use one relay row for each event name on a page (test B1-07). [TEST]
43. **Write a form-mode payload as one `JSON_LITERAL` with every key.** Take the keys from `sys_ux_event.props` of the event. Write `null` for a key with no value. Write "Add alert notifications" as a `MAP_CONTAINER` with a `TRANSLATION_LITERAL` text (test B1-07). [TEST]
44. **Name overlays the way the builder does.** Write `modalId` and `popoverElementId` as `[component-id$='<elementId>']`. Write `viewportElementId` as the plain element id. Set `bare` to `true` for a Custom modal and a viewport modal. Open and close differ only in `showModal` (test B1-08). [TEST]
45. **Write an overlay as a root node outside the layout items.** Write a viewport modal as a Custom modal with a `MACROPONENT_VIEWPORT_HEADLESS` child. Do not hand-write a modeless dialog until a fixture of the whole bundle is in the prompt. The bundle needs a `bundles` entry, a `REPEATER`, a `CONDITIONAL`, the dialog node, two presets and a controller (test B1-08). [TEST] Test OPS-1 wrote one by hand, and it opened (Chapter 7, section 7.14.7). [TEST]
46. **Write a utility panel or a dock as a root Container with `hoistedContent`.** Use `{"id":"utilityPanel","position":"left","type":"INJECTION_POINT_SOURCE"}` or `{"id":"zoneThreeHoistTarget","position":"windowManager","type":"INJECTION_POINT_SOURCE"}`. For a utility panel, add `__hasUtilityPanel` to `sys_ux_screen.macroponent_config` (test B1-09). [TEST]
47. **Pick one page mode and make its fields agree.** Responsive: `form_factors` with `custom_ff_1`, `layout.version` `3.1.0`, one `layout.queries` entry, and component styles in the node key `styles`. Not responsive: `form_factors` `{}`, `layout.version` `3.0.0`, no `queries`, and component styles in the layout item (test B1-11). [TEST]
48. **Use only known query ids.** A `queryId` is a key of `form_factors`, or `now_medium` (1280px and below), or `now_small` (500px and below). Write a value at a breakpoint as a `CLIENT_RESPONSIVE_QUERY`. Write no script for a literal value (test B1-11). [TEST]
49. **Store a script where the builder stores it.** A property script is a `sys_ux_client_script` row of the type `transform` plus `scriptSysId`. A payload script is `inlineScript` plus a copy in `clientTransformScript`. When the model removes a component, it must remove its property script rows too (test B1-13). [TEST]
50. **Write preset and bundle keys in the builder's form.** A `bundles` entry has `definitionId`, `instanceId`, `name` and `useByReference`. An override of a preset property is a key in `propertyValues`. A disabled preset event is an id in `preset.disabledEventTargetIds`. Never copy the literals of a removed preset as if they were author values (test B1-10). [TEST]
51. **Tell a sub-page from a collection page.** A sub-page of a viewport has the category `page`, and its route and its screen name the parent page. A page of a page collection has the category `sub_page`, an `extension_point` on its macroponent and on its route, and an empty `app_config`. The host viewport names the collection in `extensionPoints` with a `controllerDependencyMap` (test B1-15). [TEST]
52. **Write a test value row for each required URL parameter.** Without it the editor shows "Missing test values for URL parameters" and not the page. Write the row with `screen` set and a flat map of name to value (test B1-14). [TEST]
53. **Say that the sweep rules are write rules.** Points 41 to 52 come from sweeps that read what the builder writes. No sweep ran the pages. Where a hand-made form is proven at runtime, as for the 8-key target, say which form is proven and which form copies the builder.
54. **A settings Save does not remove a theme.** A Save of the Experience settings page in UI Builder deletes the `m2m_app_config_theme` row of the experience and inserts a new one only when the row has an empty `theme` (test B1-16). A row that holds a theme stays the same row (test UIBT-F1: same sys_id, `sys_mod_count` 0, two Saves). So write the row with `theme` set, and give no warning about a later Save. The link field is `m2m_app_config_theme.ux_app_configuration`. [TEST]
55. **Follow the parameters rule.** Write a required URL parameter in `sys_ux_app_route.fields` and an optional one in `sys_ux_app_route.optional_parameters`. Write one `props` entry for each, with `readOnly` = `true` and `mandatory` = `false`, also for a required parameter (test UIBS-03). [TEST]
56. **Let the link row decide the button order and look.** Write the final `order` and `variant` on `sys_ux_m2m_action_layout_item`. On an insert the platform copies them from the layout item, so set them with an update after the insert. The values on the layout item and on the assignment are only defaults (test B1-18). [TEST]
57. **Write page property types per name.** `chrome_toolbar`, `chrome_header` and `chrome_footer` have `type` = `json`. `alert_auto_dismiss_config` and `globalSearchDataConfigId` have `type` = `string`. `auto_expand_now_alert_message` has `type` = `boolean` (test B1-16). [TEST]
58. **Write the page mode on the screen too.** A responsive page has `sys_ux_screen.disable_auto_reflow` = `true`. A page without responsive has `false`. A component on a responsive page goes into `layout.default.items` only (test UIBS-03). [TEST] For a page with a modal, set the macroponent flag to `true` too (item 169 of section 18.11). [TEST AD2027]
59. **Write the add-on event mapping row directly.** UI Builder 30.1.12 cannot make it or show it. The user checks it on the form of `sys_ux_addon_event_mapping` (test B1-18). [TEST]
60. **Use Appendix E as the component catalogue.** It gives the `definition.id`, the properties with their defaults, the slots and the events of each component on dev435256 (test B1-06). Take property names and event names from it. Do not offer an event that has no `sys_ux_event` row. The catalogue is true for one instance and one version. [TEST]
61. **Follow the `elementId` rule.** Take the label in lower case. Replace each character that is not a letter or a digit with `_`. Add `_` and a number: `heading_1`, `now_trigger___create_1` (test B1-06). [TEST]
62. **Write `eventMappings` on every node.** Write `"eventMappings": []` when a node has no handler. Without the key the editor rule "Remove orphaned page event handlers" fails on each open, and a Save does not add the key (test UIBT-102). [TEST]
63. **Choose the node form on purpose.** The builder writes 9 keys and every property of the definition with its default (test B1-06). The runtime needs only the properties that differ from the default. Write the full form when the file must look like the builder's file. Write a translatable property as a `TRANSLATION_LITERAL` with the `code` pattern of section 18.6.3. [TEST]
64. **Write the real `event.sysId`.** A `null` id runs, but UI Builder shows one error issue for each such target. Mapping ids and target ids are free texts; keep them unique (test UIBT-101). [TEST]
65. **Never write two rows that compete.** `order` breaks no tie. Of two page properties with one name, or two routes with one `route_type`, the row with the higher sys_id wins (test UIBT-103). [TEST]
66. **Write every field on the update set path.** A commit applies no dictionary default. Without `active` the experience is "Page not found" (test UIBT-104). [TEST]
67. **Do the work of the rules on the update set path.** Check that the path is free. Rename the route ACL when a route type changes. Write `required_translations` in full. A commit does none of this (test UIBT-104). [TEST]
68. **Write `sys_update_xml.name` as `<table>_<sys_id>`.** With another text the preview fails. A wrong `display_value`, a wrong type label and another field order are harmless (test UIBT-105). [TEST]
69. **Name every visible root node in the layout, and declare every `props` name.** A root node outside `layout.default.items` is not shown. An undeclared `props` binding gives an empty value with no error (test UIBT-102). [TEST]
70. **Write `scratchPad` on a column section.** The runtime does not need it. The editor needs it for its column controls (tests UIBT-102 and B1-06). [TEST]
71. **Do not store a plain string in an alert `content`.** A UI Builder Save rewrites it to `translate(<text>)` (test UIBT-101). Which form survives a Save is not tested. [UNSURE]
72. **Tell the user that a generated page is a customer record.** No upgrade updates it, and no upgrade flags it as skipped. The Store update of UI Builder from 30.0.31 to 30.1.12 touched none of our 101 test rows (Chapter 16, section 16.9.8). [PDI] So the user owns the page from the first import. When the page is a variant of a shipped page, the user must compare it with the shipped page after each upgrade. [COMM]
73. **Never edit a shipped page; add a variant.** Most shipped pages are read-only. An edit of an editable one makes the upgrade skip the whole page record. [COMM] The model writes a new `sys_ux_screen` row and a new `sys_ux_macroponent` row with new sys_ids. It never writes a row with the sys_id of a shipped record.
74. **Watch `sys_ux_screen.order` against newly shipped variants.** The vendor can ship a new variant next to the old one. When its `order` is lower than the `order` of the generated variant, the generated page stops showing (Chapter 16, section 16.9.10, point 8). [DOC] [COMM] The prompt tells the user to check the `order` of every variant in the screen collection after each upgrade. The model leaves room below its own `order` value. An equal `order` is not safe (point 65).
75. **Name what a copy does not get.** New static tabs of a later release do not reach a customized variant. [DOC] Preset values that the customer overrode are not updated at upgrade. [DOC] Our test agrees: overridden values stayed, and values that were not overridden followed the update (test UPGRADE-TEST2, Chapter 16, section 16.9.15). [TEST] A copy of a shipped page keeps the components of its day; three old list components are now in maintenance only (Chapter 7, section 7.4.9). [DOC] So the model writes the record list bundle on a new page, and it writes a list of the user's changes into the output notes.
76. **Guard the Fluent output against the SDK traps.** Always pass `tables` to `Workspace()`. Write every field into a `defaultRecordOverrides` entry. Write sys_ids, not names, for the dashboard components `indicator-scorecard` and `list-simple`. Build after every `transform` and read the build log for `ERROR` (Chapter 13, section 13.20). [TEST]
77. **Tell the user that a second install overwrites instance changes.** `now-sdk install` writes every field that the source sets. It gives no warning and does not raise `sys_mod_count` (test UIBT-132). [TEST] So the user runs `transform` first when the page was changed in UI Builder.
78. **Keep every generated sys_id new.** A row with the sys_id of a shipped record counts as a customer change of that record. The next upgrade or Store update then skips the vendor version of it. The log row is in `sys_upgrade_history_log` with `disposition` 4 (Chapter 16, sections 16.9.2 and 16.9.10). [DOC] [COMM] No shipped skipped-record rule answers a row for a `sys_ux_*` table, so a person must review each one. [DOC] Our upgrade test confirms the skip: a Store update gave 3 customized stock records `disposition` 4 and left them as we saved them (Chapter 16, section 16.9.14). [TEST] The test changed the records in UI Builder and by the Table API. It did not import a file with a shipped sys_id. [UNSURE]
79. **Do not promise that release notes will warn the user.** The UI Builder release notes say "No updates" under removals and deprecations for Xanadu to Brazil. [DOC] Products change pages in another way: they ship a new variant, and `sys_ux_screen.order` decides (point 74). So the output notes point the user to the check list in Chapter 16, section 16.9.12.
80. **Write add-on event mappings in the scope of the page.** One report from before Vancouver shows the risk. A `sys_ux_addon_event_mapping` row in another scope than its page did not survive a promotion. The update set loader gave no error. [COMM] (Chapter 16, section 16.9.11, point 5) The model writes each mapping with the `sys_scope` of the generated page and puts it in the same update set.
81. **Write an own form action layout for a custom table.** Reports from Xanadu and Yokohama show custom form actions that vanished after an upgrade. A `sys_ux_form_action_layout` row for the table brought them back. [COMM] (Chapter 10, section 10.9.5) So the model also writes a layout row for a generated record page on a custom table. The row goes into the action configuration of the experience. Test UIBW-13 did not see the fault on UI Builder 30.1.12: a custom non-Task table with no layout row kept Save on a new-record form. [TEST] The test covered a new record only, with no upgrade in between. Keep the rule as a safety step; the reports may be out of date. [UNSURE]
82. **Name the UI Builder version that the output was made for.** Each family has a base version and two or more Store releases. Brazil has 30.0.37 and 30.1.12. [DOC] [COMM] A minor Store update changed editor code and no page record in our read (Chapter 16, section 16.9.8). [PDI] So generated page rows should survive a minor update. One update does not prove this for all updates. [UNSURE]
83. **Tell the user what a duplicate does not copy for sure.** Two sources differ on which records "Duplicate page" makes besides the macroponent. [COMM] The user may duplicate a generated page in UI Builder. The notes then tell the user to compare the copy with the source: its add-on event mappings and its client scripts. Our test of one duplicate on UI Builder 30.1.12 found a new screen, a new macroponent, new client scripts and a test values row. It found no copy of a data resource. The copy keeps the `order` of the source, so the user must set a new `order` (Chapter 16, section 16.9.14). [TEST] A second duplicate also got one `sys_ux_event` row and the audience link row of the source. After an update of the app, the copy kept code that the vendor had removed (Chapter 16, section 16.9.15). [TEST] A copied variant also copies its `sys_ux_addon_event_mapping` rows. The copies point to the copy page, keep `source_da`, `target_event`, `source_element_id` and the payload, and get `sys_package` `global` (test UIBT-202, Chapter 16, section 16.9.3). [TEST]
84. **Always write `specificity` on a declarative action assignment.** A commit does not compute `sys_declarative_action_assignment.specificity`. One row with an empty value empties the action bar of every form of that table. The value is 10 times the number of tables in the hierarchy, plus 1 each for a domain, a view and a workspace (section 18.6.6). The prompt must make the model fail its own check when the field is empty (test UIBT-114). [TEST]
85. **On the update set path, write the three helper rows of a form action.** They are `sys_ux_form_action`, `sys_ux_form_action_layout_item` and the `sys_ux_m2m_action_layout_item` link row. A commit makes none of them. The payload field rows and the payload mapping row are optional (tests UIBT-114 and UIBT-107). [TEST]
86. **Before a second import, read the current `update_guid` on the target.** The file must name the `update_guid` of the current local version in `update_guid_history`. A UI Builder Save changes it, even with no edit. Tell the user that the second import removes hand edits (test UIBT-113). [TEST]
87. **Navigate from a script with the plain shell name.** `api.emit('NAV_ITEM_SELECTED', payload)` needs no event row, no declaration and no mapping. For a custom relay, write the event row, its sys_id in `dispatched_events` and a screen mapping. `api.emit` takes the `event_name` and never throws (test UIBT-110). [TEST]
88. **Keep `${x}` and `{0}` out of translatable texts.** In a `TRANSLATION_LITERAL` message both are placeholders and show as nothing. Write such a text as a `JSON_LITERAL` (test UIBT-119). [TEST]
89. **Give each data broker its own name.** `sys_ux_data_broker.api_name` has a unique index. In an update set file, write `api_name` as `<scope>.<name>` yourself (test UIBT-108). [TEST]
90. **Use the right operation for each data resource.** Use `REFRESH` for a look-up and for a read transform. Use `EXECUTE` for a mutating transform, and read its result from `event.payload.data.output` in a `DATA_OP_SUCCEEDED` handler. Bind the whole Conditions input to state when the look-up must follow the state (test UIBT-111). [TEST]
91. **For a sub-page, let the route name the parent page and the viewport.** Write `sys_ux_screen.parent_macroponent` = the parent page, as UI Builder does. The app shell works there too. Add a handler that fires `sn_uxf.MACROPONENT_VIEWPORT_LOAD_REQUESTED`. Do not use the URL form `/<parent route>/sub/<child route>` to fill a viewport: it opens the child as its own screen (test UIBT-117). [TEST]
92. **For a page of a page collection, set `sys_ux_app_route.extension_point`.** `sys_ux_macroponent.extension_point` alone does not load the page (test UIBT-117). [TEST]
93. **Write responsive entries with `max-width` and a `reference`.** `macroponent` measures the page element, and `page` measures the browser window. `min-width` and an entry with no `reference` never match. The standard queries are `now_medium` (1280 px and below) and `now_small` (500 px and below) (test UIBT-118). [TEST]
94. **Put required route fields under `fields`.** Under `params` nothing happens. `targetRoute` `"current"` and `multiInstField` open the target as a sub-tab. No payload key replaced the current tab (test UIBT-121). [TEST]
95. **Know which value wins.** `root_component_config` of the page wins over `sys_ux_screen.macroponent_config`, key by key. A node value wins over a preset value. With a preset by hand, write `preset.controllerDependencyMap` as `{"<depKey>": "<data elementId>"}` (tests UIBT-122 and UIBT-123). [TEST]
96. **In a nested repeater, read the outer item with the category `parent`.** The address `["value", "<field>"]` gives a field of the outer item, and `["index"]` gives the outer index (test UIBT-124). [TEST]
97. **Split `sysIds` at the commas.** With more than one list row selected, `{{sysIds}}` is one string of sys_ids joined by commas with no space (test UIBT-125). [TEST]
98. **Do not use `window` in a client script, and do not list `api.data.<id>`.** A client script has no `window`. `Object.keys()` and `JSON.stringify()` return nothing for `api.data.<id>`. Read each value by its name (test UIBT-129). [TEST]
99. **Tell the user what a UI Builder Save of a shipped page costs.** One Save customizes the page and its `sys_ux_screen` row. The next update of the app skips both. UI Builder shows no notice. The skipped rows are in `sys_upgrade_history_log` with `disposition` 4; do not filter on `resolution_status` (Chapter 16, section 16.9.14). [TEST]
100. **Name the route ACL by the scope.** Global and `sn_` scopes: `now.<path>.*`. An `x_` scope: `x.<company code>.<path>.*`. For one route, end the name in the route type. A `now.<path>.*` ACL on an `x_` scope page is ignored at run time, and the page is then open to every user with `canvas_user` (tests UIBT-106 and UIBT-112). [TEST] A Fluent `Acl()` with this name works at run time. [TEST]
101. **The most specific ACL name decides alone.** `now.<path>.<route>` beats `now.<path>.*`, and that beats `*`. They do not combine. So a route ACL must name every role that may open the route, also the roles of the wide ACL (test UIBT-112). [TEST]
102. **The route ACL protects the view, not the data.** A refused page still runs its data resources, and the rows reach the browser of the refused user. Protect the data with table ACLs, field ACLs and data broker ACLs. State this in the output for every generated page that reads a table (tests UIBT-106 and UIBT-112). [TEST] The refusal is in the HTML document of the page URL, and the same document asks for the data of the real page. A refused user who holds the data broker role still runs the data broker (test UIBT-200). [TEST]
103. **Do not check access by the Roles label of UI Builder.** UI Builder looks up `now.<path>.*` in every scope. For an `x_` scope page the label is wrong in both directions. Read `sys_security_acl` by name, and open the page as a test user (test UIBT-112). [TEST]
104. **Apply the complete variant rule.** Drop inactive screens. Drop screens whose audience the user is not in. Put screens with a fitting `sys_ux_screen.screen_condition` first, and drop screens with a non-fitting one (test UIBT-206). Take the lowest `sys_ux_screen.order`. In a tie take the lowest `sys_ux_screen.sys_id`. For page properties and routes the higher sys_id wins, so do not carry that rule over. Give each variant its own `order`, and give the fallback the highest (test UIBT-109). [TEST]
105. **Always write a default variant with no audience.** With no fitting variant the user gets "Access Denied". With no active screen the user gets "Page not found" (test UIBT-109). [TEST]
106. **Write no scripted `sys_ux_screen_condition` row for a top-level variant.** The Table API refuses it, a commit lets it in, and the run time ignores it. Use an audience or `sys_ux_screen.screen_condition` (test UIBT-109). [TEST] Inside a viewport the Table API accepts such rows, but they changed nothing when the nested page was opened by URL (test UIBT-206). [TEST]
107. **Write audiences with `role_names`.** `role_names` wins over `roles`, and names match without regard to case. One of several audiences is enough. `sys_ux_applicability_m2m_screen.order` plays no part. To switch an audience off, set the link row to inactive; `sys_ux_applicability.active` = false still filters. Never write an audience with no role: it fits everyone (test UIBT-115). [TEST]
108. **Write one `sys_ux_applicability_m2m_list` row for every list.** A list with no row is hidden from users without `admin` (test UIBT-115). [TEST]
109. **Write data broker ACLs by type.** A transform data broker needs an `execute` ACL, and the ACL needs a role, or it is open to every user. Write no ACL for a GraphQL or a composite data broker: the platform ignores it. A composite fails with 500 when an inner transform refuses. A filled `acl_failure_result` comes back with status 200 as the `executionResult`, with no `output` key (test UIBT-128). [TEST]
110. **A public page needs two rows.** A `ux_route` ACL with the role `public`, and a variant audience with the role `public`. Each alone is not enough. Do not write `auth_routes` or `sys_public` for it. Do not write `sys_ux_route_permission` rows for a normal page route: they do nothing (test UIBT-142). [TEST]
111. **Upgrade safety: a duplicated variant can keep code that the vendor removed.** After one update the duplicate of our test was 72,000 characters behind, with one client script more than the new original. It still pointed to data resources that the new page no longer uses. No log row shows this. Tell the user to compare the copy with the original after each update (test UPGRADE-TEST2). [TEST]
112. **Upgrade safety: a read-only page does not stop skips.** The rows around a read-only page can be customized: its `sys_ux_screen` row, page properties, client scripts, presets, `sys_ux_list` rows and declarative actions. The update skips each of them. And one UI Builder Save of an editable page customizes the page AND its `sys_ux_screen` row. Skipped rows that the vendor also changed are under "Skipped Changes to Review"; "Revert to Base System" applies the new vendor state. Presets follow an update for values that the page does not override, so store only `preset.id` and real overrides (tests UPGRADE-TEST and UPGRADE-TEST2). [TEST]
113. **Check `api_name` before you write a broker or a client script include.** The database has a unique index on `sys_ux_data_broker.api_name` and on `sys_ux_client_script_include.api_name`. A named global application and true Global share the prefix `global.`. The Table API answers 403 for the second row. An update set commit DROPS it and still says "committed" with 0 preview problems. After every commit, read `sys_update_set_log` of the local update set for rows with the status Error (test UIBT-116). [TEST]
114. **Know what a commit fills.** It fills `api_name` of client script includes and of audiences. It does not fill the broker `api_name` and not `sys_ux_page_property.unique_name`. Write those two (test UIBT-116). [TEST]
115. **Cross-scope rules, as `admin`.** A `package_private` include imports across scopes. `private` on a broker is a picker flag only. A scoped script cannot insert into a table with `create_access` = `false`: `insert()` returns null with no error, so test the return value. A row inserted by a scoped broker script lands in Global. List each include in `includes` of the script that uses it (test UIBT-120). [TEST] A user without the admin role is not tested. [UNSURE]
116. **Compute `specificity` by the tested formula.** Assignment: 10 x table depth + 1, plus 1 for a view, plus 1 for a workspace. Form action: 10 x depth. Layout: 10 x (depth + 1) (test UIBT-126). [TEST]
117. **Plan the action bar by the tested rules.** One `action_name`: the highest `specificity` wins. One layout only: the highest `specificity`, then the lowest `order`. A new layout is stored with `use_layout_items_only` = `true` and gets stock link rows. With `false`, workspace UI actions join with no link row. A new link row by Table API takes `order`, `variant` and `table` from the layout item: PATCH them after the insert. `format_for_configurable_workspace` only makes the platform create the helper rows. Wait some minutes after a change of `active` on an assignment (test UIBT-126). [TEST]
118. **Use only model field names as tokens.** On the Form model, `{{table}}`, `{{sysId}}`, `{{isNewRecord}}`, `{{query}}` and `{{view}}` are filled. Any other token arrives as its own text (test UIBT-127). [TEST]
119. **Redirect from a declarative server script with `action.setRedirectURL(<record>)`.** A URL text gives `NOT_FOUND`. Never write `gs.setRedirect`: it redirects the next classic page of the session. A mapping to an event outside `handled_events` kills only its own button (test UIBT-127). [TEST]
120. **Delete with a `DELETE` row. Ship data rows with a link row.** A `sys_update_xml` row with `action` = `DELETE` deletes. An imported `sys_metadata_delete` row deletes nothing. A `sys_metadata_link` row with a full `payload` creates the wrapped data row on commit (test UIBT-131). [TEST]
121. **Obey the registry guards.** One registry row for each app config. A `path` of at most 2 parts. `landing_path` holds the `route_type` only; a full path lands on "Page not found". `root_macroponent` decides the shell (test UIBT-138). [TEST]
122. **Write shell page property keys that act.** Proven: `chrome_toolbar` `group` (`top`, `bottom`), `badge.count`, `presence.status`, `show`; `chrome_tab` `newTabMenu[].routeInfo.params`; `chrome_main` `maxCachedPageCount`; `alert_auto_dismiss_config`; in the portal shell the nav item types `email`, `phone`, `modal`, the item key `alert` and `primaryDisplay` `both`. No effect seen: `fuzzyCount`, `ws_navigation_mode`, `default_route_type`, `prefetch_limits` (tests UIBT-137 and UIBT-138). [TEST]
123. **Hand-written standard handlers run.** Both alert item shapes work (`status`/`content` and `type`/`message`). The loading state takes `loading`, `label`, `action` and `nonBlocking`; the action button does not end the loading. Ids of mappings and targets are free texts (test UIBT-144). [TEST]
124. **Always fill `sys_ux_composite_datasource.sort_by`.** An empty value gives no cards. Add `cardLabel` to the template `mappings`; it is the accessible name of the card (test UIBT-139). [TEST]
125. **Link every view rule and every form header to its workspace.** An open view rule acts in every configurable workspace as a fallback. An unlinked header acts in every workspace with no `headerConfigId`. A linked rule beats an open one. A workspace with a `headerConfigId` has no header fallback (test UIBT-141). [TEST]
126. **Dynamic routes and shared routes.** `source_component` must be contained in the elementId of the event source. A `param_payload` needs at least one `{{token}}`. A shared route with an `alias_route` is reached by the alias only. A `sys_ux_dependent_route` row alone does not bring the linked page into the target (test UIBT-150). [TEST]
127. **Keyboard shortcuts.** Send one platform only; the platform adds the other and stores the letter in upper case. Within one definition the higher `order` replaces the stock keys, for every user. Do not write a shortcut on a stock definition unless the user asks for it (test UIBT-151). [TEST]
128. **Never send `sys_policy` in a Table API body.** A POST stores an empty row. A PATCH is ignored (test UIBT-143). [TEST] **Never write it in update set XML either.** A commit stores `sys_policy` = `read`. That value alone makes the macroponent read-only, also for `admin` and in Global. The Table API cannot clear it (test UIBW-03). [TEST]
129. **Tell the user about the Workspaces menu.** A new entry always shows in a new session. In a running session a reload was enough in two tests (UIBT-143 and PV110-T7) and not in two others (UIBT-11, and PV110-T7 in round 2); the cause is not known. Say: reload first, then log in again (tests UIBT-11 and UIBT-143). [TEST] [UNSURE]
130. **Compatibility: accept old page shapes when you read.** These shapes of a 2023 export still run on UI Builder 30.1.12 and open in the editor with no repair prompt: 13-key composition nodes; no `form_factors`, `keyboard_shortcuts` or `style_config`; layout `3.0.0`; `root_component_config` `{ }`; Java-style JSON text; `landing_path` with the full path (rendered at the full URL only); `unique_name` without `.global.`; a screen `label` as `TRANSLATION_LITERAL`. When you write, use today's shapes: layout `3.0.0` hides the breakpoint picker, and a full `landing_path` fails on a new experience (Share import, Chapter 16, section 16.4.12; test UIBT-138). [TEST]
131. **Do not write `sys_ux_lib_component_slot` rows for UI Builder 30.1.12.** The table does not exist there. The slots come from `sys_ux_macroponent.root_component_definition.availableSlots`. A row of a missing table gives a preview error whose only answer is "Skip remote update" (test UIBT-105). [TEST]
132. **For a parent with named slots, write no `overrides.layout`.** Write `overrides.composition` with a `slot` on each child. With `overrides.layout` every slot stayed empty on a hand-made page. [TEST] UI Builder 30.1.12 writes exactly this form for named-slot parents, custom and stock, and at runtime every child sat in its slot (test UIBS-40). [TEST] Write `overrides.layout` and `slot: null` only for a default-slot parent, as the builder does.
133. **Address a custom component event as `<scope name>.<sys_ux_event.event_name>`.** Put the `sys_ux_event` sys_id in `sourceEventSysId` and `sourceEventDefinition.id` (Share import). [TEST]
134. **Report component drift yourself.** Compare the `propertyValues` keys of each node with `sys_ux_macroponent.props` of the component on the target. Compare each event mapping with `dispatched_events`. No platform tool reports removed properties, new properties or a deprecated event row, and the editor hides the old mapping (Chapter 16, section 16.9.16). [TEST]
135. **Write a theme with its `m2m_app_theme` row.** A theme set alone has no effect (Share import). [TEST]
136. **Always write `decision_type`, `active` and `admin_overrides` on an ACL row.** A commit applies no dictionary default, also not on `sys_security_acl` (tests UIBT-104 and UIBT-F2). `active` and `admin_overrides` stay `false` when the payload leaves them out. `decision_type` is empty at the commit. The script action "Update ACL default decision_type" then sets `allow` on every ACL with an empty value, about 10 seconds later. So an ACL meant as "Deny Unless" (`deny`) that arrives with an empty value becomes "Allow If". Do not rely on the script action. `sys_app.license_model` = `none` on the Share imports is not explained (section 18.8.1). [TEST] [UNSURE] This point is for the update set path. A Fluent install applies the defaults: `active` and `admin_overrides` read `true` with no element, and `Acl()` always writes `decision_type` (test UIBT-226). [TEST]
137. **Never write `sys_policy`.** Leave the element out of every generated record. `read` alone makes a macroponent read-only, also for `admin`, and the Table API cannot remove it (test UIBW-03). [TEST]
138. **Keep a plain route beside a `modalContainerViewport` route.** A page whose only route has `parent_macroponent_composition_element_id` = `modalContainerViewport` is hidden in the page list of UI Builder (test UIBW-10). [TEST] The nested route must name the page that holds the viewport. At runtime the modal uses the nested route and the URL uses the plain one (test UIBT-205). [TEST]
139. **Set a new object or array in generated client scripts.** Write `api.setState('x', {...old, k: v})` or `[...old]`. Never set the old object after a change in place: no new render follows (test UIBW-19). [TEST]
140. **Never leave `sys_ux_screen.macroponent` or `sys_ux_screen.screen_type` empty.** The page shows "Page not found" (tests UIBW-15 and UIBW-16). [TEST]
141. **A cleanup of a page deletes four rows.** Delete `sys_ux_app_route`, `sys_ux_screen_type`, `sys_ux_screen` and `sys_ux_macroponent`, plus the test values row. Tell the user that **Delete page** in UI Builder 30.1.12 removes only the route, although its dialog says the variants go too (test UIBS-15). [TEST]
142. **When a page gets a new URL path, write `sys_ux_app_config.landing_path` again if it was the landing page.** The builder does not follow a rename (test UIBS-15). [TEST]
143. **When an experience gets a new URL path, write the route ACL with the new name.** In one builder test the ACL kept the old name (test UIBS-12). The cause is not proven. [TEST] [UNSURE]
144. **Name URL parameters as one word.** `myParam` passes. The page settings refuse `my param` and `my_param` with "The following fields are invalid: [Required parameters]" (test UIBS-14). [TEST]
145. **Write node `styles` as `{"default":{…}}`.** A Styles panel edit drops a flat map (test UIBS-13). [TEST]
146. **Know the five shell pairs.** Use the `root_macroponent` and `parent_app` pair of section 18.5 for each shell of the create dialog (tests B1-16 and UIBS-11). [TEST]
147. **Write the ACL also for "no roles".** The builder makes the ACL `now.<path>.*` with no role row when the Roles field is empty (test UIBS-11). The access result for a user without admin is not tested. [TEST] [UNSURE]
148. **Performance keys are optional, and one field needs care.** `data[].cachePolicy` = `{"active":true,"policy":"CACHE_ONLY","ttl":<number>}`, `data[].headers` = `{"<name>":{"type":"JSON_LITERAL","value":"<value>"}}`, node `renderStrategy` = `"priority"`, and one `sys_ux_screen_attrs` row with `advanced_performance_settings`. Write `sys_ux_screen_attrs.required_translations` as `[]`; the builder writes a broken text there (test UIBS-19). [TEST]
149. **For a page collection, map the dialog to `controller_dependencies`.** Controller > `definition.id`, Label > `definition.name`, ID > `depKey`. The tab label is `sys_ux_app_route.name`. On the host Tabs node write an `items[]` entry of `type` `extension_point` and an `extensionPoints[]` entry with `controllerDependencyMap` (test UIBS-16). [TEST]
150. **A template page is a deep copy.** Write a new macroponent with `extends` = Page Template and no link to the template. Only a legacy "Use the original page" screen points at the shipped macroponent (test UIBS-17). [TEST]
151. **Use `recordCountLimit` for the List controller limit**, not `rowLimit` or `childrenRowLimit` (test UIBS-16). [TEST]
152. **Store an image by its `db_image` name** in `propertyValues.src` or `propertyValues.icon`, and a saved filter as its encoded query (test UIBS-19). [TEST]
153. **Do not write user choices.** Sort, Personalize form, start page, Display switches, builder favourites and dark mode are `sys_user_preference` rows. Workspace tabs are in the browser `localStorage`. Dashboards that a user makes are `par_dashboard*` rows; a Technical editor dashboard adds a page to the experience "Advanced Dashboards" (tests UIBS-21, 22, 23 and 28). [TEST]
154. **A hand-made `EVENT` target on a component's own dispatched event** uses `event.apiName` `global.<EVENT_NAME>` and `event.sysId`. The component editor accepts it (test UIBW-08). [TEST]
155. **On the Fluent path, write `specificity` and all helper rows yourself.** An install computes no `specificity` on `sys_declarative_action_assignment`, `sys_ux_form_action` or `sys_ux_form_action_layout`. It makes no form action row, no layout item, no link row and no payload row. `use_layout_items_only` stays as written (test UIBT-226). [TEST]
156. **After a Fluent install, check `syslog` for "Duplicate entry".** An install drops a row whose stored `api_name` exists, and the install log still says "Installation completed". The source of the log line is `com.glide.ui.ServletErrorListener`. Check that each `api_name` is free before the install (test UIBT-226). [TEST]
157. **On the Fluent path, defaults are applied and rules do not run.** A left-out field gets its dictionary default: `active` on a registry row is `true`. A field that a business rule fills stays empty. No rule checks the path, the path depth or the number of registry rows of an app config. Do these checks in the generator (test UIBT-226). [TEST]
158. **Treat `api_name` of an audience and of an include as shown, not stored.** The field is calculated (`sys_dictionary.virtual` = `true`). Write `api_name` on every include. Never query by `api_name` to find a row that a commit or an install wrote without the value (test UIBT-226). [TEST]
159. **Removing a `Record()` from a Fluent source deletes the row.** The build writes a `DELETE` file, and every later build writes it again. Say this to the user before a row is removed (test UIBT-226). [TEST]
160. **Do not write `sys_policy`, `NaN` or an empty `decision_type` in a `Record()`.** The type check refuses the last two (TS2322). The install stores `sys_policy` as written (test UIBT-226). [TEST]
161. **State the complete security rule in the output.** The route ACL protects the view. The refusal is carried in the HTML document of `GET /now/<path>/<route>`, and that document also asks for the data of the real page. Table ACLs, field ACLs and data broker ACLs must protect the data. Give every transform data broker an `execute` ACL with a role. An `execute` ACL with no role is open to every logged-in user, also to a refused one; a guest gets 403 (tests UIBT-200 and UIBT-207). [TEST]
162. **Always name a role for an experience.** An empty Roles field in Create > Experience gives a scripted `isLoggedIn()` ACL, and every logged-in user gets in (test UIBT-200). [TEST]
163. **Write a scripted route ACL with `answer =`.** It follows the same name rule as a plain one. Its role row and its script are joined with AND. With no role row the script alone decides, also for a user without `canvas_user` (test UIBT-207). [TEST]
164. **Write the variant rule with conditions.** The five steps are: drop inactive screens; drop screens whose audience the user is not in; put screens with a fitting `sys_ux_screen.screen_condition` first and drop non-fitting ones; take the lowest `sys_ux_screen.order`; in a tie take the lowest `sys_ux_screen.sys_id`. Give the fallback variant no condition and no audience (test UIBT-206). [TEST]
165. **Write `auth_routes` for a Portal App Shell experience only.** Each key names a route of the same experience. Write no `sys_ux_route_permission` row for a page route. Do not put a secret in a route name: a public page names every route (test UIBT-207). [TEST]
166. **Never use the manifest key `id`.** It sets `sys_ux_lib_component.sys_id` as written, also a text that is not 32 hex characters (test UIBT-155). [TEST]
167. **Never reuse a component tag across scopes.** The second deploy fails its inserts with 403, still prints "Finished deploying!", and links the first component to the second bundle through one `sys_ux_lib_component_m2m_asset` row. The tag then runs the code of the second project (test UIBT-155). [TEST]
168. **Do not trust "Finished deploying!".** A deploy by a user without the role `admin` into a scope that `admin` made writes empty `sys_ux_lib_component_attr` rows. Tell the user to check those rows, or to deploy as `admin` (test UIBT-156). [TEST]
169. **Do not promise the UI interaction builder.** On dev435256 the builder cannot draw its canvas: 36 Diagram Builder records of `sn_ui_int_modals` are missing, and an update and a repair did not load them. "Unchanged" in `sys_upgrade_history_log` does not prove that a record exists (Chapter 10, section 10.5.6; Chapter 16, section 16.9.17). [PDI] [TEST]
170. **Write every input of a stock data resource with its default.** UI Builder 30.1.12 writes each input as `{"type":"JSON_LITERAL","value":<default>}`; it writes `inputValues` `{}` only for a broker with no inputs (test UIBS-07). Write Create, Update, Delete, Update Multiple and Delete Multiple as `EXPLICIT`, and all other stock resources as `EAGER`. Chapter 5, section 5.7.4, has the `definition.type` of 31 resources. [TEST]
171. **Send the inputs of a mutating resource in the `EXECUTE` payload.** `EXECUTE` ignores the stored `inputValues`. An empty payload still fires `DATA_OP_SUCCEEDED` and makes nothing. Read the new sys_id at `event.payload.data.output.data.GlideRecord_Mutation.insert_<table>.sys_id.value` (test UIBT-208). [TEST]
172. **Write `cachePolicy.ttl` in milliseconds.** 1000 is about 1 s, and 300000 about 5 minutes. The cache survives a page reload. Avoid very small values; one result with `ttl` 5 was odd (test UIBT-208). [TEST] The Network form stores `{"active":true,"delay":<n>,"policy":"NETWORK_ONLY"}`, and the dialog adds `headers` `{}` (test UIBS-41). [TEST]
173. **Never rely on "Reapply Changes" to restore a customization.** It applies the vendor file again: a deleted record stays deleted, and a reverted record stays on the vendor version (test UIBT-202, Chapter 16, section 16.9.18). Tell the user to keep the customer version before a revert. [TEST]
174. **Expect a copied variant to own copies of its add-on event mappings.** "Duplicate" copies the `sys_ux_addon_event_mapping` rows of the source to the copy page, with `sys_package` `global` (test UIBT-202). Do not write them again for a copied variant. [TEST]
175. **Keep a modal route and a plain route apart.** A route into `modalContainerViewport` must name the page that holds the viewport. The modal uses that route, and the URL uses the plain route of the same `route_type` (test UIBT-205). [TEST]

Points 176 to 190 come from the construct tests of prompt v1.0 on 2026-11-29 (section 18.13.13). A model wrote each answer from the prompt alone, and a tester applied it on dev435256, UI Builder 30.1.12. They are tested rules. [TEST]

176. **Write `"version": "3.1.0"` in every `overrides.layout`.** Without it the children of a Container or Custom modal are 0x0 pixels, with no error in the preview, the build, the console or the editor (tests T4 to T6, `tests/prompt-v1/T4/A/result.md`). Make the offline check flag a missing `version` at every depth. [TEST]
177. **Write `repeatWith` as a top-level key of the `REPEATER` node.** Inside `propertyValues` it gives "No content available" and Data array `null`, with no error anywhere (test T3, `tests/prompt-v1/T3/A/result.md`). [TEST]
178. **Do not give row items `flex: 1 1 0px` when a breakpoint turns the row into a column.** The items collapse to their padding height (test T5, `tests/prompt-v1/T5/A/result.md`). The row-to-column switch itself works with one `layout.queries` entry (Chapter 7, section 7.6.7). [TEST]
179. **Check a registry path under its own URL root.** `/now/<path>` and `/x/<vendor>/<path>` are separate. The same `path` in Global and in an `x_` app never clashed (tests T1 to T10). A pre-flight query for a path must filter by the prefix, or it reports a false clash. [TEST]
180. **Read the UI Builder version from `sys_scope`.** `sys_store_app` answers 403 to `now-sdk query`. Read `sys_scope` with `scope=sn_ui_builder`, field `version` (all runs). [TEST]
181. **Read `sys_app.source` and `sys_app.version` in the pre-flight; do not default them.** A wrong `application_version` in the set element was harmless (tests T12/A-named, T12/A-scoped). A Fluent-made named global app has `sys_app.source` = `global`, so its `unique_name` prefix is `global`, not the app sys_id (section 18.7.5). [TEST]
182. **On the Fluent path, check that each role name is free.** A `Record()` of `sys_user_role` with an existing `name` is dropped with no log line. `Acl({ roles: [name] })` then binds to the existing role of that name (test T10/C, `tests/prompt-v1/T10/C/result.md`). [TEST]
183. **Count 2 `sys_module` rows in each Fluent install.** The scope count is the `Record()` rows, plus the rows of the other calls, plus 2 (tests T10/C, T12/C). [TEST]
184. **Write `client_action: ''` on a Fluent `sys_declarative_action_assignment`, and literals in `data`.** Without `client_action` the build fails with TS2741. A string joined with `+` fails with TS303. For the two-build method, leave the dependent `Record()` and its import out of the first build (test T8/C, `tests/prompt-v1/T8/C/result.md`). [TEST]
185. **Check pages read-only by the editor URL.** `/now/builder/ui/edit/experience/<registry sys_id>/<route sys_id>/<screen sys_id>` opens a page of any scope read-only, with no application switch. The middle part is the `sys_ux_app_route` sys_id, never the route name (item 149). `/now/builder/ui/experience/<sys_ux_app_config sys_id>` stays blank. A workspace record page takes 30 to 90 seconds on its first open (tests T7 to T12 and the v1.1 reruns). [TEST]
186. **Do not promise "No roles found" for an `x_` experience.** UI Builder shows the role of a `now.<path>.*` ACL of another experience with the same path (tests T2/C, T10/C). [TEST]
187. **Do not promise a colour for `status: 'success'`.** It is not a schema value. The alert is neutral with a check icon. Use `positive` for green (test T4). [TEST]
188. **For a portal page header, set `--now-canvas-header-container--background-color`.** `--now-unified-nav_header--background-color` has no effect on a Portal App Shell page that is served alone (test T9, `tests/prompt-v1/T9/A/result.md`). [TEST]
189. **For a change on the update set path, keep the target's `sys_created_on` and `sys_created_by`.** The commit stores the payload dates (test T11/A). On the Fluent path, keep the same project, `scopeId` and `keys.ts`. Do not use `sys_updated_on`, `sys_mod_count` or `sys_update_xml` to find a change by others; a Fluent install moves none of them. Compare only the fields that the source sets, because `transform` always adds `sys_domain`, `sys_domain_path`, empty page fields and `sys_name` (test T11/C). [TEST]
190. **Say which export a copied record page needs.** "Export > XML" gives a plain `<unload>` record file, not an update set (tests T7/A, T8/A). A copied stock page does not pass the node rules for generated pages. [TEST]
191. **Forbid code outside `function handler`.** Make it a critical rule and a checker error (item 148). [TEST]
192. **Print both tested modal forms.** A generator cannot copy shapes from test files it cannot see; the handled page event form needs the fewest rows (Chapter 7, section 7.14.5). [TEST]
193. **Do not promise that a tab's sub-page is loaded before the tab opens.** It is not in the DOM until the tab is selected (Chapter 7, section 7.13). [TEST]
194. **Give one rule for an existing role's sys_id.** On the update set path write the base-system id with a required pre-flight and a rebuild command; on the Fluent path write the role by name. Every blind run found the base `itil` id right on the PDI. [TEST]
195. **Do not stop a cross-scope write on `sys_db_object.access`.** The field was empty and the write worked (Chapter 14). [TEST]
196. **Make the theme default one experience.** A shell theme (G2) changes every user's shell; take it only when the user says so in words.

Points 197 to 203 come from the games of 2026-12-24 (section 18.13.16). They are about the method, not about one JSON key. [TEST]

197. **Give the prompt whole small pages, not only shapes.** With one complete example of a clock, an include and a stop on leave, a fresh model wrote two games that ran at the first try. [TEST]
198. **A build and a read-back do not prove a page.** The faults of items 150, 151, 152, 156 to 161 and 163 all passed the build and the read-back. A run in a browser found them. [TEST]
199. **Ask for a run by a user without `admin`.** The run as the player showed that the page for leads is closed. A run as `admin` cannot show that. [TEST]
200. **Tell the user about the browser before the page.** A full local storage empties a good chart (item 162). [TEST]
201. **Every read command needs `-q`.** The CLI refuses a query without it. A check of `syslog` must name the own app or table. [TEST]
202. **Search a new build for `action="DELETE"`.** A row that leaves the source leaves the instance at the next install (Chapter 13, section 13.2.6). [TEST]
203. **Put the rights of the app into the package.** After the first full run, read `sys_scope_privilege` and write one `CrossScopePrivilege()` for each row of the app (Chapter 13, section 13.10.5). The rows were seen. A refusal without them is not tested. [TEST] [UNSURE]
204. **Refuse the `elementId` `root` in the checker.** No message shows the fault (item 164). [TEST AD2027]
205. **Name every include of a chain, and write no `'use strict'` in an include that takes `{ imports }`** (items 166 and 167). [TEST PONDLIGHT]
206. **Say in the output that own data rows install once.** A later change needs a script (item 165). [TEST AD2027]
207. **Choose the shell by what the user should see.** For one page with no tabs and no side menu, take the UXR Base Experience Shell with the Unified Navigation app shell as `parent_app` (Chapter 3, section 3.4). [TEST PONDLIGHT]
208. **Set both reflow flags to `true` on a page with a modal for a phone width** (item 169). [TEST AD2027]
209. **Use only icon names that were seen drawing**, or let the user test a new name (item 168). [TEST AD2027]
210. **Do not rely on `NOW_INPUT#VALUE_SET` alone for a required field** (item 184). Write `manageInvalid` `true` and `invalid` `false` beside `required` `true`, and check for an empty text in the Save script (test PV110-PROBE). [TEST] Add the check "type, leave the field, delete, Save: no new record".
211. **Open a modal with `preserveState` `true` when a script closes it and changes a state that it shows** (item 185, test PV110-PROBE). [TEST] On a modal with a form this was not tested. [UNSURE]
212. **Give a rights row the sys_id of the row that the platform made** (item 175). [TEST AD2027]
213. **Make the sys_id of a theme asset from the hash of its file** (item 176). [TEST AD2027]
214. **Give a portal experience pages of its own for 403 and 404** (item 179). That the platform sends a user with no sign-in to the 403 page was not seen. [TEST AD2027] [UNSURE]
