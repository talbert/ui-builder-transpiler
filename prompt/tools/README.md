# Tools for the UI Builder transpiler prompt (phase 4)

Offline helpers for the two write paths of the prompt (version 1.10): **A** update set XML and **C** Fluent SDK.
Target: UI Builder 30.1.12 on Brazil (tested on dev435256). Python 3 standard library only, no network.
Run every tool with `python3 -I`. Rule ids (for example `PJ-004!`) are the ids of `prompt/LEDGER.md` (shipped with the prompt);
a `!` marks a critical rule. Exit codes of the checkers: **0** clean (notes allowed), **1** warnings, **2** errors.

## The one input form: a JSON record list

```json
[
  {"table": "sys_ux_app_config", "sys_id": "<32 lower-case hex>", "fields": {"name": "My App", "active": "true", "landing_path": "home"}},
  {"table": "sys_ux_macroponent", "sys_id": "<32 hex>", "fields": {"composition": [ ... ], "layout": { ... }, "category": "page"}}
]
```

- A field value is text, `true`/`false`, a number, a JSON object or list (for a JSON field; written as indented JSON
  text), or a reference object `{"value": "<sys_id>", "display_value": "..."}` (its other keys become XML attributes).
- Leave out the metadata fields (`sys_id` inside `fields`, `sys_scope`, `sys_package`, `sys_update_name`,
  `sys_created_*`, `sys_updated_*`, `sys_mod_count`, `sys_name`, `sys_class_name`, `sys_policy`); the writers set them.
- Optional writer hints per record (made by `xml_to_records.py`; a model does not need them): `sys_name`,
  `target_name`, `table_field`, `translated`, `payload_tail`, `omit`.
- v1.1 hints a model may write: `"copy_from_export": true` on a stand-in page row (for `splice_record_page.py`);
  `"copied_page": true` (set by that tool: the checks treat the stock forms of the copied page as notes);
  `"keep_meta": {"sys_created_on": ..., "sys_created_by": ..., "sys_mod_count": ...}` on a changed row.

## Tools

| Tool | What it does |
|---|---|
| `check_page.py <page.json> [--target-rows <rows.json>] [--copied <ids>]` | Lints one page: `{"page": {...}, "screen": {...}, "client_scripts": [...], "events": [...], "brokers": [...], "includes": [...], "presets": [...]}`, a bare `sys_ux_macroponent` row, or a record list (every page in it, with the rows around it). |
| `check_update_set.py <file.xml> [--previous <earlier.xml>] [--target-rows <rows.json>] [--copied <ids>]` | Lints an update set file; runs every page row through `check_page.py`. `--target-rows`: rows on the target that a change file leaves out. `--copied`: copied stock pages. |
| `to_update_set.py <records.json> -o <out.xml> --name "<set>" [scope options] [--previous <earlier.xml>]` | Writes the update set file in the exact shape of the tested files (port of `tests/import/gen.py`, `_J-backlog1/jlib.py`, `_K-backlog2/klib.py`: sorted fields, entity-escaped payload, `sys_translated_text` tail, Java hash, wrapper fields). Then runs the check. Writes the manifest `<out without .xml>.manifest.json` (guids and hashes; a later `--previous` needs the XML file) and prints its path on a `manifest:` line, after the line `wrote <out>: <n> bytes, <n> rows`. With `--previous`, a changed row keeps `sys_created_on`/`sys_created_by` of the earlier file and gets `sys_mod_count` + 1. |
| `to_fluent.py <records.json> -o <dir>/src/fluent/<name>.now.ts` | Writes `Record()` rows with `$id: Now.ID['<sys_id>']`, JSON fields as template strings with the three escapes of ch13 13.18.10, route and broker ACLs as `Acl()` (without `active`, `admin_overrides`, `advanced`, `decision_type`: `Acl()` sets the defaults itself, ACC-033; `decisionType` only for deny; a WARN when the record list has another value, v1.9), `client_action: ''` and the role array on an action assignment, `sys_domain`/`sys_domain_path` when given. Empty fields are left out (FLU-028), except an empty `parent_app` (G1). Imports only the calls the file uses. Then runs the page checks. It does not write `Workspace()`, `UxListMenuConfig()` or `Applicability()`. |
| `verify_readback.py <records.json> <dir> [--alias <a>] [--global \| --urls --instance <host>]` | Without read-back files: prints the `npx now-sdk query ... -q "sys_idIN..." -f ...` commands, each with the absolute path of `<dir>` on this computer (so on another computer run the tool again, CHK-018); route ACL role rows are read only by their ACL (`sys_security_aclIN...`). With them: reports MISSING rows, CHANGED fields (JSON compared parsed), FILLED fields; an `Acl()` role row bound to another role of the same name is a note. Where to run: the `npx` commands from the Fluent project folder after `npm install` (path C). **Path A** has no project: `--global` (v1.7; the easier way) prints `now-sdk query` with no `npx`, for a global install (`npm install -g @servicenow/sdk`), which runs from any folder and writes the files; `--urls --instance <host>` (the fallback; v1.7, `--instance` v1.8) prints browser `JSONv2` URLs on that host to open and save by hand (no `now-sdk`, no alias). `--instance` takes `dev12345.service-now.com`, `dev12345` or `https://dev12345.service-now.com`; a missing or placeholder host (`<instance>`, `your-instance`) is refused: error V12, exit 2, no URLs (v1.8). `--alias` is the user's alias (prompt question A8); without it the commands have no `-a`, so `now-sdk` uses the default alias: note V10, exit 0 (v1.6). A placeholder `--alias` (`<alias>`, `YOUR_ALIAS`) is refused: error V11, exit 2. `--check-commands <file> ...` checks saved command and URL files for a placeholder alias (V11) and a placeholder host such as `<instance>` (V12, v1.8); do not run it on an answer that keeps `<instance>` for the user to replace. The `__status` key of each row of a `JSONv2` file is not a field: it is never reported as V06 (v1.8). A read-back file that is empty or not JSON is V09 (EMPTY), not MISSING. |
| `xml_to_records.py <file.xml or folder> [-o records.json] [--plain]` | Reads an update set file, a plain "Export > XML" record file, or a Fluent build output (`dist/app/update/` or one file of it) back into a record list. |
| `splice_record_page.py <records.json> --export <export.xml> -o <records.spliced.json>` | Copies an exported page (a workspace record page) into the stand-in row (`"copy_from_export": true`) under its new sys_id and name; copies its own client scripts when the export has them; stops on relay rows. Writes a new file and never changes `<records.json>` (v1.4): without `-o` it writes `<records>.spliced.json`, and it refuses `-o` equal to the input, so the splice can run again after a fix of the input. Prints `wrote <out>: <n> rows` (v1.5). |
| `catalog.json` | Compact component catalogue (ids, labels, slots, property names) of UI Builder 30.1.12, from test B1-06. Since v1.10 also `sn-now-list-menu`, the component of the preset "List menu"; its key `presets` names that preset (CP52). |
| `fluent_template/` | Clean Fluent project skeleton (SDK 4.14.3) with `npm run new-scope-id`, for a **new** app only (to change an installed app, change its own project); see its README for the warnings and commands. Order (v1.7): set `scope` and `name`, `npm install`, the FLU-043 pre-flight, then `npm run new-scope-id`. `package.json` has no script that reaches an instance (`deploy` removed in v1.8, `transform` and `types` in v1.10): with no `-a` such a script goes to the default alias with no word about it. The steps of its README take the alias from one shell variable and stop when it is empty (v1.10). |
| `selftest.sh` | Runs everything on the tested files and the broken fixtures (below). |

Scope options of `to_update_set.py` (ledger ID-007!): Global `--scope global` (default). Named app in global scope:
`--scope-id <app sys_id> --scope-name "<app>" --scope-string global`. `x_` app: `--scope-id <app sys_id>
--scope-name "<app>" --scope-string x_<vendor>_<app> --scope-version <v>`.

`<sys_policy/>`: every tested file carried an empty element, and the writer keeps that shape by default (tested; UPG-003!
asks for it since v1.3). `--omit-sys-policy` leaves the element out (not run on the instance). A non-empty value is an error.

## Checks

### check_page.py

| Id | Sev. | Rule | Check |
|---|---|---|---|
| CP01 | error | PJ-002! | every JSON field parses (`composition`, `layout`, `data`, `state_properties`, `internal_event_mappings`, `form_factors`, `props`, `required_translations`, ...; screen `event_mappings`, `macroponent_config`) |
| CP02 | error | PJ-002! | each JSON field has the right type (list or object) |
| CP03 | note | PJ-013, EDT-004 | an empty JSON field (UI Builder writes `[]`/`{}`); page `bundles` or screen `event_mappings` as empty text (write `[]`, the default since v1.4) |
| CP04 | error | PJ-001! | `category` page/sub_page, `extends` = Page Template, `schema_version` 1.0.0. A row with `category` `controller` is not judged as a page (note; v1.10): only its bindings, state and scripts are checked |
| CP05 | error/note | UPG-003! | `sys_policy` with a value (error); empty element (note) |
| CP06 | error | PJ-004!, ID-005!, ID-010! | every node has `eventMappings` (a list), `elementId`, `definition` |
| CP07 | warning/note | PJ-021, PJ-020 | `elementLabel`; the other builder keys (`isHidden`, `preset`, `propertyValues`, `slot`, `styles`); the older 13-key form (`isHero`, `isNonDestructive`, `extensionPoints`) is a warning since v1.4 (a note on a `--copied` page; a node-level `items` alone is the Tabs form and is not flagged) (C16 settled: 9 keys) |
| CP08 | error | PJ-005! | children under `node.composition` instead of `overrides.composition` |
| CP09 | error | ID-005! | `elementId` unique across the whole tree, `overrides.composition` and `conditionals[].item` at every depth |
| CP10 | error/warning | PJ-006!, PJ-023, OVL-008 | `definition.id` is 32 hex for MACROPONENT types and is in the component catalogue or the set; type names for headless viewport, repeater, conditional; legacy Viewport Modal id |
| CP11 | error/warning | LAY-001! | node `styles` only `null` or `{"default":..., "queries":...}` (error); an empty `{}` (warning since v1.4: write `null`) |
| CP12 | error/warning | CMP-002! | no `overrides.layout` on a parent with named slots; child `slot` is a slot of the parent (catalogue `prompt/tools/catalog.json`; skipped with a note when it is missing) |
| CP13 | error | LAY-006! | `overrides.layout` items name children of the same `overrides.composition` |
| CP14 | error | PJ-003! | no `${` or `{0}` in a `TRANSLATION_LITERAL` message |
| CP15 | error | LAY-003!, LAY-002! | `layout` present and has `version` |
| CP16 | error | LAY-006! | every `layout.default.items[].element_id` is a root node |
| CP17 | error/note | LAY-002!, OVL-007 | every root node is in the layout, except overlays (named in a `[component-id$='...']` payload, or a modal/popover/dialog by id, label or catalogue label) |
| CP18 | error | LAY-004! | every `layout.queries` and style `queryId` is a `form_factors` key or `now_medium`/`now_small` |
| CP19 | error | LAY-005! | each form factor has `max-width` and `reference` (macroponent or page) |
| CP20-CP23 | error/warning | DATA-007!, DATA-015, DATA-009!, DATA-013 | data `elementId` unique; `definition.type` in COMPOSITE, GRAPHQL, CLIENT_STATE, TRANSFORM, SCRIPTLET, REST, CONTROLLER, DELEGATE; 32-hex id; `readEvaluationMode` EAGER/EXPLICIT; a writing resource (the five stock Create/Update/Delete ids, or a set broker with `mutates_server_data` true) is not EAGER; builder keys of a data entry |
| CP24-CP25 | error | SCR-001!, SCR-002! | every `CLIENT_SCRIPT` target / `scriptSysId` names a given script row, and that row's `macroponent` is this page |
| CP26 | warning | EVT-002! | `EVENT` target with `sysId` null |
| CP27-CP29 | error/warning | EVT-002!, EVT-010 | a relay target `<scope>.<EVENT>_RELAY_<page>` has its event id in `dispatched_events`, a mapping in the screen `event_mappings`, the event row's `event_name` matches, the relay names this page |
| CP30 | error | DATA-001!, DATA-002! | `DATABROKER_OP`: `parentResourceId` is a data elementId, `dataBrokerId` its definition id, operation REFRESH/EXECUTE |
| CP31-CP33 | error/warning | DATA-008!, STATE-005 (CP32), STATE-001! (CP33) | binding addresses: data output -> data elementId; state -> `state_properties`; props context -> `props` |
| CP34 | error | OVL-003! | each `[component-id$='x']` names an existing node |
| CP35 | warning | PJ-016 | each `TRANSLATION_LITERAL` message is in `required_translations` |
| CP36 | error | EXP-010! | screen `macroponent` and `screen_type` not empty |
| CP37-CP38 | error/warning | SCR-002!, SCR-008, SCR-003! | script row has `macroponent`; `type` `default` with `function handler(...)` for a handler, or `transform` with `function evaluateProperty(...)` for a computed property (v1.10); no `window.`, no GlideAjax (words in comments and strings do not count, v1.10) |
| CP39 | error | LAY-003! | every non-empty `overrides.layout` has `version` (v1.1: without it the children draw at 0 by 0 px; blind tests T4 to T6) |
| CP40 | error/note | CMP-017! | a REPEATER has `repeatWith` on the node, not in `propertyValues` (v1.1: blind test T3); a stock repeater with a preset and no `repeatWith` is a note |
| CP42 | warning | THM-015 | a theme of one experience (named by `m2m_app_config_theme`) sets the Unified Navigation header variable, not `--now-canvas-header-container--background-color` (v1.1: blind test T9) |
| CP41 | warning | LAY-016 | a node `styles.default.flex` with a 0 basis on a page that stacks in a column query (v1.1: blind test T5) |
| CP43 | error | SCR-025! | a page client script has code outside `function handler` (for example a helper function declared before it); the script then does nothing, with no error (v1.2: blind rerun T4 path C) |
| CP44 | warning | STATE-006! | a field component whose `VALUE_SET` writes a client state (the "Set client state parameter" handler with a literal `propName`, or a page script that sets the state from `event.payload.value`) has no `value` bound to that state; or, on a page that writes (an `EXECUTE` operation or a script that calls `.execute(`), nothing clears the state (`api.setState('<name>', '')` or the handler with a literal empty value). A reopened modal then shows an empty field while the state keeps the last text, and a second Save with an empty field sends it (v1.9: rerun of v1.8, test T4 on both paths) |
| CP45 | error | LAY-013! | a `CLIENT_RESPONSIVE_QUERY` has `default` and `queries` inside `value`; without it the whole page is white (v1.10, OPS-1) |
| CP46 | error | OVL-018 | one page in two screens of **one** collection with different `parent_macroponent` (v1.10). The same page in screens of different collections is a normal stock form and is not reported (92 pages on the test instance have it; none has it inside one collection) |
| CP47 | warning | SCR-003! | a client script or an include uses a global name that does not exist there: a bare `setTimeout`, `setInterval`, `clearTimeout` or `clearInterval`, `fetch`, `document`, `globalThis`, `crypto`, `performance`, `window` without a dot, `localStorage`, `sessionStorage`, `navigator`, `location`, `requestAnimationFrame`, `alert`, `confirm`, `prompt` (v1.10). A name that the script declares itself is not reported |
| CP48 | warning | SCR-026! | `api.state` read in the callback of a timer or of `.then()`; or in a function of the same script that the callback names, when that function writes the same state or starts itself again; or a value copied from `api.state` before the timer that the callback writes back to the same state (v1.10) |
| CP49 | warning | LAY-017 | `gap`, `flex-wrap`, `align-items` or `justify-content` in the node `styles` of a Container that has an `overrides.layout` (v1.10) |
| CP50 | warning | EVT-031 | a client script that only `keyboard_shortcuts` names: the browser never gets it (v1.10). The targets of `keyboard_shortcuts` also get the checks CP24 to CP30 |
| CP51 | warning | EVT-028! | a page script (or an include that it lists) starts an interval, or a timer that starts itself again after 1000 ms or more or after a delay that is not a plain number (a timer that fires once is not reported), and the page has no `MACROPONENT_PROPERTY_CHANGED` handler or no `screen` entry in `props` (v1.10). Not for sub-pages, nor for pages whose screens have another parent than the Workspace App Shell |
| CP52 | error | CMP-015 | the preset of a node belongs to another component: read from the `sys_ux_component_preset` rows of the record list (or `--target-rows`) and from `presets` in `catalog.json` (v1.10) |
| CP53 | warning | PJ-038 | an object as an operand of `CONCAT` (also inside `STRING` or `SLICE`), when the page proves it: a literal object, a state whose first value is an object at that address, or a whole output, row or field of "Look up multiple records", also through a repeater item (v1.10) |
| CP54 | error | ID-043! | a node (any depth, also in a conditional) or a data entry has the `elementId` `root`: the page stays at "Loading..." with an empty console (v1.10). Seen in a browser for nodes, not tried for data entries |
| CP55 | error | SCR-032 | `'use strict'` in a function of a handler, a transform script or an include whose brackets hold `{ }`, `[ ]`, `...` or a default value: JavaScript refuses the function (v1.10). In a function with plain names, such as `() => {`, it is right |
| CP56 | warning | CMP-027 | an Audio player has more than one address in a literal `sources`, or the page maps `ENDED` of a player and has two or more players (v1.10) |
| CP57 | warning | CMP-023 | the literal `css` of a Stylized text begins with `:host` or an at-rule such as `@keyframes` or `@media` (comments do not count): the component puts `div ` before the first rule, so that rule is lost (v1.10). A `css` from a binding is not read |
| CP58 | warning | STATE-006! | an Input, Textarea, Input password or Input URL with a literal `required` true fills a client state on `VALUE_SET` (the "Set client state parameter" handler, or a page script that calls `setState(`), with no `manageInvalid` and no `INVALID_SET` handler: when the user empties the field no `VALUE_SET` comes, and a Save sends the deleted text (v1.10, PV110-PROBE; the last two components by their code only). A `required` or `manageInvalid` from a binding is not judged |

On a page marked as copied (`--copied`, or `"copied_page": true`), CP07, CP10, CP11, CP13, CP24, CP26 and CP30 findings are
notes: the stock record page of a workspace has older forms that work (flat styles, a transform script named by
`CLIENT_TRANSFORM_SCRIPT`, controller operations). A `scriptSysId` inside a `CLIENT_TRANSFORM_SCRIPT` value is never
a handler script of the page: it gives a warning (check it exists on the target), not CP24 SCR-001!.

### check_update_set.py

| Id | Sev. | Rule | Check |
|---|---|---|---|
| U01 | error | ENV-004!, ENV-001! | well-formed XML; `<unload>`; a `sys_remote_update_set`; each row's `remote_update_set` is a set of the file |
| U02 | error | ENV-001!, ID-003! | `sys_update_xml.name` = `<table>_<sys_id>` of the payload; payload `sys_update_name` equal; `record_update table=` equal; sys_id 32 hex |
| U03 | error | ENV-004! | the payload parses and has a record element |
| U04 | error | USP-002! | no field-less rows (only metadata) |
| U05 | error | ENV-001!, ID-003! | duplicate row names, a sys_id in two tables, duplicate wrapper sys_ids |
| U06 | (CP..) | | every page row through check_page.py |
| U07 | error/warning | ACT-002!, ACT-003! | `sys_declarative_action_assignment.specificity` present, not empty, an integer (1-3 for `global`); `sys_ux_form_action(_layout).specificity` present |
| U08 | error | ACC-004! | ACL `active`, `admin_overrides`, `decision_type` present and not empty (`advanced`: warning) |
| U09 | error/warning | ACC-003!, ACC-006!, DATA-004! | a route ACL has a role row in the set (or a script/condition); a broker ACL is `execute`, named by the broker sys_id, with a role |
| U10 | error/warning | ACC-001! | route ACL name `now.<path>.*` in Global or a named global app, `x.<company code>.<path>.*` in an `x_` scope (scope from `application_scope`); path equals a registry path of the set |
| U11 | error/warning | EXP-003!, EXP-004!, EXP-006! | app config `active`; `landing_path` not empty, no `/`, a `route_type` of a route of that app config in the set (warning when the set has no route for it); one registry per app config |
| U12 | error/warning/note | EXP-005!, ID-006!, EXP-011!, EXP-002! | registry `active`, path at most 2 parts and plain characters, unique in the set, `parent_app` (an empty one is a **note** when the set holds the `m2m_app_config_theme` row of this experience: a theme of one experience (G1), THM-001!; else a warning), `root_macroponent`, `admin_panel` |
| U13 | error/note | UPG-003! | `sys_policy` with a value (error); empty elements counted (note: the tested shape that UPG-003! asks for) |
| U14 | error | ENV-003! | no `sys_metadata_delete` rows |
| U15 | error/warning | ENV-002! | with `--previous`: a row of the earlier file names the earlier `update_guid` in `update_guid_history` (error when the payload changed, which collides in preview; warning when unchanged) |
| U16 | warning/note | DATA-003!, ID-004! | brokers and client script includes have `api_name` (its freedom on the target is a note: needs the instance) |
| U17 | error | EXP-010! | every `sys_ux_screen` has `macroponent` and `screen_type` |
| U18 | error | EXP-008!, EXP-007! | one page property name per experience, one `route_type` per app config; a `json` page property parses |
| U19 | note | ENV-001! | `payload_hash` is the Java hash of the payload |
| U20-U21 | warning | ENV-001!, PJ-015 | wrapper `type` present; payload scope equals the set scope |
| U22 | warning | DATA-004! | each transform/REST broker of the set has its execute ACL in the set |

### verify_readback.py

V01 MISSING row (error, CHK-001!), V02 role row made by `Acl()` under another sys_id (note), V03 other class, V04
`sys_policy` on the instance, V05 field not read, V06 FILLED field (warning when sent empty, note when not sent),
V07 CHANGED field (error, CHK-003!), V08 no read-back file for a table (warning), V09 EMPTY: a read-back file is empty or
not JSON, so its rows are not checked; run its command again (warning, v1.5), V10 no `--alias` was given, so the
printed commands have no `-a` and use the default alias (note, exit 0; v1.5 printed `<alias>` and exited 1; changed in
v1.6), V11 a placeholder alias (`<alias>`, `<your alias>`, `YOUR_ALIAS`, `[-a <alias>]`) in `--alias` or, with
`--check-commands`, in a saved command file (error, exit 2, v1.6), V12 a missing or placeholder instance host
(`<instance>`, `<your instance>`, `your-instance`, `{{instance}}`) in `--urls`/`--instance` or, with `--check-commands`,
in a saved command or URL file (error, exit 2, v1.8), V13 a `now-sdk query` with no `-q` in a saved command file (error,
exit 2, v1.10). `--urls` and `--global` (v1.7) change only the printed form; the
findings are the same.

## Self-test

```sh
bash prompt/tools/selftest.sh
```

It runs (221 cases on 2026-12-25, all pass; in the public copy 149 pass and 58 are skipped, because they need raw test files that are not published). The tested files written before v1.4 use the older 13-key node form, so their cases run with `--old-nodes`:
1. `check_update_set.py` on the files imported on dev435256: UIBT-23-XML, UIBT-09, UIBT-100, UIBT-111, UIBT-114 p/w,
   UIBT-107 a/c are clean. Expected findings: UIBT-107 b (flat `styles` on a copied List node, LAY-001!),
   UIBT-107 d (portal with empty `parent_app`, warning), UIBT-114 o (the empty `specificity` that emptied every
   incident action bar, ACT-002!), UIBT-104 c (D fields left out on purpose), UIBT-108 (empty `api_name` on
   purpose), UIBT-00e file 2 with `--previous` (exactly the page row that collided in the test).
2. `check_page.py` on the set C page: clean.
3. 11 broken pages and 8 broken update sets under `fixtures/bad/` (made by `fixtures/make_fixtures.py` from the
   tested files): each gives its expected error id.
4. Round trip: each of the 11 tested files -> `xml_to_records` -> `to_update_set.py` equals the tested file once the
   new ids are masked (set sys_id, `remote_sys_id`, wrapper sys_ids, `update_guid`, `update_guid_history`,
   `sys_recorded_at`); payloads and hashes are byte-equal. Also: set C in an `x_` scope, and a second import with
   `--previous`.
5. `to_fluent.py` on set C and on an escape probe; `node` evaluates the output with stub `Record`/`Acl`/`Now` and
   every field text equals the record list (skipped when `node` is missing).
6. `verify_readback.py`: commands printed; the UIBT-23-XML read-back after the commit is clean; a removed row and a
   changed `layout` are reported.
7. v1.10: `fixtures/good/v110_records.json`, one app with the right form for each of CP45 to CP58, is clean; each broken copy
   `fixtures/bad/v110_*.json` gives its one finding and nothing else.
8. `fluent_template/` has no `keys.ts`, `node_modules`, `dist`, `target`; `scopeId` is a placeholder.

## Not built, or only partly

- **References to rows on the target** (ID-008!, PJ-006!, DATA-007!): only checked against the set and the component
  catalogue; a broker, controller, event or script on the instance cannot be seen offline. Same for free `api_name`
  (ID-004!) and free registry `path` (ID-006!, EXP-012!).
- **`specificity` value** (ACT-002!): presence and integer form only; the table depth needs the table hierarchy of the
  instance (only `global` is checked).
- **`propertyValues` keys against the component's properties**: not built; the catalogue lists properties, but inherited
  properties of extended components would give false findings.
- **Preset literals** (CMP-003!), **variant order ties** (ACC-011!), **audience/default variant** (ACC-012!): not built.
- **DELETE rows** (ENV-003!): `to_update_set.py` writes only INSERT_OR_UPDATE rows; the checker only flags
  `sys_metadata_delete`. A batch file with child sets (two scopes, 18.9.6, untested) is not supported.
- **Theme asset attachments**: kept byte for byte on a round trip (`payload_tail`), but not generated from a record list.
- **Fluent**: `Workspace()`, `UxListMenuConfig()` and `defaultRecordOverrides` are not generated (only `Record()` and
  `Acl()`); `Acl()` `decisionType` deny is untested. Empty fields are left out (dictionary default, as the installed
  UIBT-80 source did; FLU-028), except an empty `parent_app`; `--keep-empty` writes every empty field.
- **Screen relay mapping** (EVT-002!): found by the relay name in the screen `event_mappings` text, not by parsing
  each mapping's target.
- **`<sys_policy/>`**: the default output keeps the tested empty element; leaving it out (`--omit-sys-policy`) was
  not run on the instance.

## Changes in v1.2 (2026-11-29, from the blind reruns with prompt v1.1)

- `check_page.py`: new error P43 (CP43 since v1.4) (SCR-025!) for code outside `function handler`; the tab ids of a Tabs node are read from the node-level `items` too (the tested form); with `--copied`, a `schema_version` other than 1.0.0 is a note (the record page that `Workspace()` builds). Run `check_page.py built.json --copied <record page sys_id>` on a path C workspace.
- `to_update_set.py`: writes no file while the record list still holds a `{{placeholder}}` or a stand-in row of `splice_record_page.py`.
- `verify_readback.py`: a `sys_security_acl_role.sys_user_role` reference with a role `name` (what `Acl()` and the path C build write) is a note V02 when the instance holds another sys_id: the install binds the role by name (FLU-042).

## Changes in v1.3 (2026-11-30, from the full rerun with prompt v1.2)

- `verify_readback.py`: every printed command writes to the absolute path of the read-back folder, so the commands work from the project folder and from the folder of `records.json` (v1.2 reruns T3, T5). A `sys_security_acl_role` row whose ACL is in the record list is read only by its ACL: on path C `Acl()` makes the row under a new sys_id, so a `sys_idIN` query for the record-list id read nothing (ACC-037).
- `to_fluent.py`: keeps an empty `parent_app` on `sys_ux_page_registry` without `--keep-empty` (a G1 experience needs it empty; FLU-028). Imports only `Record` or `Acl` when the file uses only one of them (an unused import stopped the build with TS6133, v1.2 rerun T7/C).
- `check_update_set.py`: U12 gives a note, not a warning, for an empty `parent_app` when the set holds the `m2m_app_config_theme` row of that experience (G1, EXP-002!, THM-001!). The U13 and P05 (CP05 since v1.4) notes now say that the empty `<sys_policy/>` is the tested shape that UPG-003! asks for.
- `selftest.sh`: 8 new cases from `tests/prompt-v1.2`; the Fluent build folder case uses the kept build output of UIBT-226 when the git-ignored `dist/` of T11/C is missing (a fresh clone).

## Changes in v1.10 (2026-12-25, from the full rerun with prompt v1.9 and from a whole app built with it, test OPS-1)

- `fluent_template/README.md`: every command that reaches the instance takes the alias from the variable `ALIAS` and
  stops when it is empty; the extra scope query only after a shortening; the second rename; the search for
  `action="DELETE"` before an install; one place for `records.json`; the folder for XML files.
- `fluent_template/package.json`: the scripts `transform` and `types` are removed (they reach the default alias).
- `fluent_template/.gitignore`: also `readback/` and `*.log`.
- The seven tools write no `__pycache__` folder any more.
- `check_page.py`: fourteen new checks, CP45 to CP58 (table above). On the pages of three finished games they give three
  lines: two real faults of CP58 (an emptied `required` field, in Ops Floor) and one page with a timer that never leaves (CP51). On older states of the same game and on its test pages they find the real faults: the value that made a page
  white (CP45), and the `gap` words that did nothing (CP49).
- `check_page.py`: CP54 to CP57 (table above), from two more games on the same instance. They report nothing on 728
  `sys_ux_macroponent` rows read on that instance (the pages of three games, and other pages with a Stylized text), nor on the
  `records.json` files of the v1.9 and v1.10 tests.
- `check_page.py`: a `sys_ux_macroponent` row with `category` `controller` is no longer an error CP04. A root with
  `hoistedContent` (a dock or a utility panel) outside `layout.default.items` is the right form (CMP-005): a note, no longer
  an error CP17. CP38 no longer reads the words of comments and strings.
- `check_page.py`: a client script with `type` `transform` and `function evaluateProperty` is right (CP37, test PV110-T13). New: CP37
  when a property names a script of another type, or a handler names a `transform` script. CP32 names STATE-005.
- `catalog.json`: `9c14401e25035251d5ea66326d73bdfb` (`sn-now-list-menu`), read on the instance.
- `check_page.py`: no warning for `extensionPoints` on a tabs or viewport node, for a `UXF#...` operation, or for a controller
  data entry with no `readEvaluationMode`: these forms ran (Appendix H.4).
- `to_fluent.py`: a route ACL for every signed-in user gets `securityAttribute: 'user_is_authenticated'` (ACC-039). Any other
  attribute gives a note.
- `verify_readback.py` (from T13, a small game on path C): `sys_db_object`, `sys_dictionary` and `sys_documentation` rows are read and
  compared by name, because the platform gives the rows of a `Table()` sys_ids of its own; before, 7 right rows were MISSING.
  New finding V13. 5 new cases in `selftest.sh`.
- `check_page.py`: CP58 (table above), from the probe PV110-PROBE. In 543 record files of `tests/` it names only the faulty forms of
  the probe page and the T4 create forms of v1.0 to v1.10, which all have the fault. So the v1.7 T4/A list, clean until now, gets CP58.
- `make_fixtures.py`, `selftest.sh`: 27 new fixtures and 63 new cases (v1.10 block).

## Changes in v1.9 (2026-11-30, from the full rerun with prompt v1.8)

- `check_page.py`: new warning CP44 (STATE-006!): an Input whose `VALUE_SET` writes a client state needs its `value`
  bound to the state, and a page that writes needs a clear of the state (rerun T4 of v1.8 failed on both paths: an
  empty Save after a good Save sent the old text and made a second incident). The v1.8 T4 record lists give two
  CP44 warnings each; the v1.7 T4/A record list (bound and cleared) is clean.
- `verify_readback.py`: the header of the printed `npx` commands names the path A forms `--urls --instance <host>`
  and `--global` (it still said `--urls <instance URL>`; rerun T3/C, T9/A, T12/C).
- `to_fluent.py`: the docstring says why `Acl()` has no `active`, `admin_overrides`, `advanced` and `decision_type`
  (ACC-004!, ACC-033); a WARN line when the record list has another value for one of the first three.
- `fluent_template/README.md`: the full clean-up list after a generator's own build (`dist/`, `target/`, `.now/`,
  `src/fluent/generated/keys.ts`, `node_modules/`, `package-lock.json`, logs) and the row count from that build; the
  shortening of a scope past 18 characters cuts the first word of the app part, never its end, and checks the result
  against the `_<n>` form of another app.
- `README.md`: version 1.9; CP44; the `fluent_template/` row says that the `deploy` script is removed; the `to_fluent.py` row.
- `selftest.sh`: new cases (v1.9 block).

## Changes in v1.8 (2026-11-30, from the full rerun with prompt v1.7)

- `verify_readback.py`: new `--instance <host>` (with `--urls`, or alone): the browser URLs use that host. A missing
  or placeholder host is error V12 (exit 2, no URLs), like V11 for the alias (v1.7 rerun T1/A, T5/A, T9/A, T10/A,
  T12/A: every URL kept `<instance>` and the tool took it with exit 0). `--check-commands` reports `<instance>` in a
  saved command or URL file as V12. The `__status` key of a `JSONv2` row is no longer a V06 note (rerun T1/A).
  `--urls https://<host>` still works.
- `fluent_template/package.json`: the `deploy` script is removed: it ran `now-sdk install` with no `-a`, so on the
  default alias with no word about it (rerun T3/C). `fluent_template/README.md`: warning 3 says so; one new-name rule
  for both cases of the pre-flight (`_<n>` and "<app name> <n>"), the exact way to shorten a scope past 18 characters,
  and what a generator that builds the project for its own checks does (the `scopeId` placeholder back, no `dist/`).
- `README.md`: version 1.8; V12; the `verify_readback.py` row.
- `selftest.sh`: new cases (v1.8 block); the v1.7 `--urls` case now uses the host `dev12345.service-now.com`
  (`example` is a placeholder host now).

## Changes in v1.7 (2026-11-30, from the full rerun with prompt v1.6)

- `verify_readback.py`: new `--global`: the commands start with `now-sdk query` (no `npx`), for a path A user with a
  global `now-sdk`; the tests ran every read this way from folders with no project. The header line of the printed
  commands says where to run them; `--urls` (browser URLs, no SDK) is now the path A default of the prompt (v1.6
  rerun T1/A, T6/A, T12/A: `npx now-sdk` from a folder with no project). Docstring: the current behaviour first, V01
  to V11, a short history.
- `fluent_template/README.md`: `npm install` comes before the FLU-043 pre-flight (`npx` needs the SDK), and
  `npm run new-scope-id` after it (v1.6 rerun T1/C: the check compared a `scopeId` that did not exist yet). New
  name rule: `_2`, `_3` ... on the app part of a taken scope, at most 18 characters; a new app name from the user's
  prefix and the purpose. Note that `npm run deploy` uses the default alias (the `deploy` script was removed in v1.8).
- `README.md`: version 1.7; the `verify_readback.py` and `fluent_template/` rows.
- `selftest.sh`: new cases (v1.7 block).

## Changes in v1.6 (2026-11-30, from the full rerun with prompt v1.5)

- `verify_readback.py`: no `--alias` now means the default alias: the commands have no `-a`, the tool prints note V10
  and exits 0 (v1.5 printed `<alias>` and exited 1, and answers then made up aliases or kept `YOUR_ALIAS`; v1.5 rerun
  T1/C-nametaken, T3/C, T4/C, T6/C, T10/C, T12/C). A placeholder `--alias` is error V11 (exit 2, no commands).
  New `--check-commands <file> ...`: reads saved command files and reports each placeholder alias as V11.
- `fluent_template/README.md`: the commands have no `-a` (default alias) and say how to add one; it no longer tells
  the user to make an alias. The FLU-043 pre-flight is step 1, with the rule for a new name when the scope or only
  the name is taken.
- `selftest.sh`: 10 new cases (v1.6 block); the v1.5 V10 case now expects note V10 and exit 0.

## Changes in v1.5 (2026-11-30, from the full rerun with prompt v1.4)

- `verify_readback.py`: the V02 note names the role of the record list (`itil` (by name)) and the role sys_id on the
  instance; it printed an empty value (`not :`, `sent ```) when the record list named the role by name only (v1.4 rerun
  T1/C, T2/C, T9/C, T11/C). A read-back file that is empty or not JSON is now V09 EMPTY with the hint to run its command
  again; it was reported as MISSING rows (V01) (rerun T6/A). Without `--alias` the commands hold `<alias>`: the tool
  prints warning V10 at the top and exits 1 (rerun T8/C saved such a file).
- `splice_record_page.py`: prints `wrote <out>: <n> rows` (rerun T7/A: an answer said 31 rows for a file of 30).
- `to_update_set.py`: prints `manifest: <path>` (reruns T10/A, T12/A: answers wrote `<name>.xml.manifest.json`).
- `selftest.sh`: 7 new cases (V02 text, V09 and no V01 on an empty file, V10 and its exit code, no `<alias>` with `--alias`, the splice row count, the manifest line). One old case now gives `--alias pdi`.

## Changes in v1.4 (2026-11-30, from the full rerun with prompt v1.3)

- **Check ids.** The findings of `check_page.py` are now `CP01` to `CP43` (they were `P01` to `P43`). A bare `P01` to `P109` is
  only a pattern of the prompt (Section 13.2). Old name to new name: add `C` (`P07` is now `CP07`, `P39` is now `CP39`).
  The ids of `check_update_set.py` (`U..`) and `verify_readback.py` (`V..`) did not change.
- `check_page.py`: the older 13-key node form (`isHero`, `isNonDestructive`, `extensionPoints`) is a warning CP07, and node
  `styles` `{}` is a warning CP11 (template A.2 of v1.3 had both). A node-level `items` alone is the Tabs form and is not
  flagged. `--old-nodes` makes both notes, for a page that exists on the target or a tested file older than v1.4;
  `check_update_set.py`, `to_update_set.py` and `to_fluent.py` take the same option. `--copied` also makes them notes.
- `check_page.py`: a page `bundles` or a screen `event_mappings` written as empty text is a note CP03: write `[]`, the one
  default of the prompt since v1.4 (EXP-026, EDT-004).
- `splice_record_page.py`: never writes over its input. Without `-o` it writes `<records>.spliced.json`; `-o` equal to the
  input stops with exit 2. So the splice can run again after a fix of `records.json` (v1.3 rerun T7/A).
- `selftest.sh`: 8 new cases (old node form and `{}` warnings, the `bundles` note, no bare `P..` id, the two splice
  cases, and the v1.3 rerun T1 record lists on both paths, which are clean).
