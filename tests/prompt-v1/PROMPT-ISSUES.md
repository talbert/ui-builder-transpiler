# Prompt v1.0 issues found by the blind tests

Each issue comes from a generator's `gen-notes.md` or a tester's `result.md`. "Seen by" names the runs that hit it. The fix round works from this list.

## From the generators (before any apply)

| # | Issue | Prompt place | Seen by |
|---|---|---|---|
| G1 | No sys_id for common roles such as `itil`, but path A needs one, and the prompt forbids guessing a target sys_id. Generators used the base-system id from memory plus a pre-flight check. Decide: list known role ids in Section 5 with `[TARGET_VERIFY]`, or tell the model to ask, or write the role by name (test whether an import resolves `name=`). | 0.1, 3.8, 5.1, 15.1 | T1–T3, T10, T12 |
| G2 | Appendix A.2 (Fluent set C) placeholders are shifted by one row (for example the ACL row uses `{{sys_ux_page_property}}`), and A.2 differs in content from A.1. | A.1, A.2, Section 4 | T1–T3, T10, T12 |
| G3 | Template values disagree with the rules: `sys_domain_path` (`global` in A.1, `/` in A.2 and ENV-011); screen `event_mappings` and `bundles` (`""` in A.1, `[]` in A.2, EXP-026, EDT-004); `required_translations` entry (2 keys in A.1, 3 in A.2 and PJ-016). | A.1, A.2 | T1–T3, T10, T12 |
| G4 | `sys_uib_screen_test_values`: A.1, 4.2 and EXP-034 write it; EXP-029, EDT-010 and ENV-012 say leave it out. | A.1, rules | T1–T3, T10, T12 |
| G5 | `unique_name`: 8.3 says the registry sys_id, ID-019 says the page sys_id; the source for a named global app is unclear. | 8.3, ID-019, ID-007 | T1–T3, T12 |
| G6 | Event targets: templates write 8 keys, Appendix F.4 says the builder writes 10; which to generate is not said. | 7.4, A.1, F.4, EVT-008 | T1–T3, T10, T12 |
| G7 | `TRANSLATION_LITERAL` code form in ID-021, but all templates write `null`. | ID-021 | T10, T12 |
| G8 | The direct handler form (P22) and the relay default (EVT-009/011) need a `sys_ux_event` sys_id and the relay's props, which are not printed. Notification `icon` value not given. | 13 P22, EVT-009/011, Section 5 | T1–T3, T12 |
| G9 | Page `props` entry: "11 keys" but the keys are never printed. | PJ-024, P49 | T3 |
| G10 | No container example for `overrides` / `overrides.layout`; no `styles` shape for a container. | PJ-020, 7.x | T3 |
| G11 | Cards: the only tested card list is EVAM, with no template; Card Base Container click setting not documented. Navigation from a repeater item is an open gap. | 13.5, Appendix H | T3 |
| G12 | Registry path uniqueness: does it span `/now/` and `/x/` experiences? PLAN uses one path for both A and C. | ID-006, 14.x | T1–T3, T10 |
| G13 | No template for a `sys_user_role` row; no rule for naming a new role in an `x_` app; no mention of the SDK `Role()` call; does `Acl()` find a role made in the same install? | 3.8, USP-016, 13.4.1, Section 6 | T10 |
| G14 | No template for `sys_ux_applicability_m2m_screen`; the tool has no type label for it. | 11.3, P83, ENV-008, tools | T10 |
| G15 | `admin_overrides` letting admin through a `ux_route` ACL is implied but not stated. ACC-011! gives no numbers for variant `order`. | Section 11, ACC-011 | T10 |
| G16 | Named global app needs `application_version` and `sys_app.source`; neither is in the ask-first list. | 1.2, ENV-006, ID-019, 15.1 | T12 |
| G17 | Missing defaults: question E1, button labels (15.1.3), the T12 path C title. | 15.1 | T12 |
| G18 | Output format does not say whether a large XML file goes inline in the answer. | The default | T1–T3, T10 |
| G19 | Row-count query in 14.3 uses the local set sys_id, which the user does not know before the commit; 14.4 cannot count `sys_metadata` exactly. CHK-002! "both name fields" undefined. | 14.3, 14.4, CHK-002 | T1–T3, T10 |
| G20 | `to_fluent.py` drops empty fields and `sys_domain`/`sys_domain_path`, against FLU-028 and A.2. | tools, FLU-028 | T1–T3 |
| G21 | Tools are not self-contained: `check_page.py` reads `tests/uibt/B1-06/catalog.json`; the tools README names `prompt/work/LEDGER.md`. Both must ship in or with `prompt/`. | tools | T1–T3 |
| G22 | Section 16 repeats Appendix E word for word for the critical rules. | 16, E | T10 |
| G23 | Toolbox component count: 204 in H.1, 206 in the intro. No rule for showing a bare number from state. | H, 13 | T1–T3 |

| G24 | Shapes never printed: Custom modal node, Tabs `items` entries, headless Viewport node, `queries` inside node `styles`, the relay `sys_ux_event` row and its `props`, a screen relay mapping as JSON (F.3 is words only). | 7.x, F.3, A | T4–T6 |
| G25 | Missing values: the number field in Create Record output (P40 gives the sys_id only); the `DATA_OP_FAILED` prefix; Aggregation Query input names; Input `label`/`required` not in its catalogue line. | 13 P40, H | T4–T6 |
| G26 | No tested form for "row on wide, column on phone" (template query is column-only), or loading a viewport on a tab click. | 7.x, 13 | T5, T6 |
| G27 | E4 has no default for a plain (non-workspace) experience shell; 14.2 does not say how to make a `now-sdk` alias; DATA-028 cross-scope write warning has no check. | 15.1, 14.2, DATA-028 | T4–T6 |

| G28 | Path A workspaces have no record page: 4.5 forbids writing it from memory and wants an export, with no tool to splice it in. The generator wrote its own `fill_inputs.py`. Needs a tool (`splice_record_page.py`) or a tested template. Does a copied page need new relay or client-script rows (SCR-006!)? | 4.5, A.4, WSP-030 | T7, T8 |
| G29 | Path C `actionConfigId` needs the registry sys_id that `Workspace()` makes; the only method is build, read keys.ts, build again (WSP-019). | 6.4, WSP-019 | T8 |
| G30 | `view` page property: WSP-002! forbids the A.4 template value `workspace-<id>`, which gives the default view E6 asks for. A.4 `required_translations` has leftovers; E8 "no + entries" vs template `newTabMenu`. | WSP-002, A.4, 15.1 | T7 |
| G31 | WSP-022 and WSP-024 still say "not imported as an update set", against Z1-E and Z1-E2 in 4.5 and 4.6. | WSP-022, WSP-024 | T7 |
| G32 | Tool gaps: `to_update_set.py` lacks type labels for 7 tables (ENV-008, ENV-020); `to_fluent.py` writes `required_user_role_names` as a string; cannot write `Workspace()`/`UxListMenuConfig()`/`Applicability()`; import line for them not shown. | tools, 6.2, 6.4 | T7–T9 |
| G33 | `Acl()` property names for `decision_type`, `active`, `admin_overrides` not given (ACC-033). | 6.3, ACC-033 | T7 |
| G34 | T8: no path A template for `sys_ux_action_config` and `sys_ux_form_action_layout`; ACT-029 `action_attributes` `{}` vs A.8 `""`; D4 default (server code) vs a browser message; WSP-005! warning vs "no list menu". | A.6, A.8, ACT-029, 15.1, WSP-005 | T8 |
| G35 | T9: which portal shell G1 works on (P96 vs 4.9 vs EXP-002!/ID-011); no path A G1 template; no tested CSS variable for a portal header background; "primary colour" key ambiguous; theme value format "R, G, B" vs "R,G,B". | 4.9, P96, A.9 | T9 |

| G36 | Changing a page (T11): D.5 lets unchanged rows be left out, but the tools then report SCR-001! for scripts that exist on the target, and rule 6 says fix every error. Tools need a "rows on target" input (for example `--target-rows <records.json>`). | D.5, The default rule 6, 15.4, tools | T11 A |
| G37 | Nothing says a change to an existing Fluent app must keep the same project, scopeId and `keys.ts`; 6.1 and 14.2 (clean skeleton, `new-scope-id`) would make a second app. | 6.1, 14.2, FLU-001!, D.6 | T11 C |
| G38 | No tool reads `.now.ts`, so a hand change to a Fluent page cannot be checked; D.6 says run `now-sdk transform` first, but it rewrites the source in place (run it in a copy). | D.1, D.6, FLU-012!, 6.5 | T11 C |
| G39 | D.2 `update_guid` wording suggests the old guid is reused; 1.5 does not say whether `--previous` behaviour is tested; no full `EVENT` target JSON for "Set client state parameter" with a literal; 14.4 row count is written for new apps only. | D.2, 1.5, P15, 7.4, 14.4 | T11 |

## From the testers

| # | Issue | Prompt place | Seen by |
|---|---|---|---|
| R1 | **Critical.** Children inside a Container or Custom modal draw at 0x0 px (nothing shows, no console error) when the node's `overrides.layout` has no `"version": "3.1.0"`. LAY-003! is read as the page `layout` only; it must cover every `overrides.layout`. Print Container and Custom modal nodes with it; `check_page.py` must flag it. After a hand PATCH, all other guesses in T4–T6 worked. | LAY-003!, 13.3 item 11, 7.x, A, tools | T4–T6 (all 6 runs, R FAIL) |
| R2 | "Row on wide, column on phone": `flex: 1 1 0px` on each card squashes it to its padding in the column breakpoint (cards 34 px high). Needs a tested form. | 7.x, P06/P07, LAY-004! | T5 |
| R3 | Registry path is unique per URL root only: `/now/uibm-p<n>` and `/x/906694/uibm-p<n>` both work. The path C pre-flight query wrongly reports a clash once path A is in. | ID-006, 14.x | T4–T6 |
| R4 | Version pre-flight cannot run: `sys_store_app` returns 403 to the Table API and `now-sdk query`. | 14.x | T4–T6 |
| R5 | A `success` notification shows a neutral outlined message with a check icon, not green as the answers promise. | P22 | T4 |
| R7 | **Critical.** Repeater shape wrong: 7.6 says `repeatWith` goes in `propertyValues`; the tested shape (Z2-G-P04) has it as a top-level node key. P28 is ambiguous. Nothing flags it (UI Builder shows "Data array = null"). After a hand fix, all T3 guesses worked (Card Base Container `interaction=click`, item navigation, 11-key `sysId` property, CONCAT query). | 7.6, P28, tools | T3 (both paths, R and B FAIL) |
| R8 | ACC-014! says UI Builder shows "Roles: No roles found" on an x_ experience; T2/C shows "itil". | ACC-014! | T2 |
| R9 | The S check cannot run as written: Save stays disabled with no change; on path C a Save needs an application switch. | 14, CHK | T1–T3 |
| R10 | App version default 1.0.0 is wrong (test apps are 0.0.1); the commit works anyway but the answer's own pre-flight then fails. Read the version in pre-flight, or say a mismatch is harmless. | 1.2, ENV-006, 15.3 | T12 named, scoped |
| R11 | `unique_name` prefix for a named global app: model used the app sys_id; `sys_app.source` is `global` there. Always read `sys_app.source` in pre-flight. (Links G5, G16.) | 8.3, 10.1 | T12 named |
| R12 | UI Builder version check: read `sys_scope` `scope=sn_ui_builder` instead of `sys_store_app` (403). (Same as R4.) | 15.3 | T10, T12 |
| R13 | Fluent `Record(sys_user_role)` with an existing name is dropped silently, with no syslog line; 14.4's syslog check misses it; only read-back finds it. | 14.4, 0.2, CHK-002! | T10 C |
| R14 | `Acl({roles:[name]})` writes the role by name; if the sys_id is missing on the target, the install binds to the existing role of that name. Document it and the risk. | 6.3 | T10 C |
| R15 | Path C row count leaves out the 2 `sys_module` rows every install adds. | 14.4 | T10, T12 |
| R16 | "Select the application first" is not needed for a read-only B check (editor by URL shows "Edit in original scope"), and it changes the shared session's application. | EXP-015, CHK-014 | T10, T12 |
| R17 | `verify_readback.py` reports MISSING for an `Acl()` role row that was bound to another role; should be a note. | tools | T10 C |
| R18 | D.6 "nobody changed the page" check stops a correct change: `transform` output always differs (adds `sys_domain`/`sys_domain_path`, 7 empty page fields, `sys_name` on scripts). Say which differences are noise, or compare only fields the source sets. | D.6, FLU-011! | T11 C |
| R19 | A Fluent install moves neither `sys_updated_on` nor `sys_mod_count`, and a scoped page has no `sys_update_xml`; only transform or a field compare shows a change. | D.6 | T11 C |
| R20 | Path A change file overwrites the page's `sys_created_on` (writer puts generation time in `sys_created_on`/`sys_updated_on`, 0 in `sys_mod_count`). For a changed row, keep the target's values or leave them out. | D.5, 1.5, tools | T11 A |
| R21 | **Critical.** Record-page export for path A workspaces fails: Export > XML gives a plain `<unload>` record file, but `xml_to_records.py` reads only `sys_update_xml` rows ("found 0 page rows"). Tool must accept a plain export. (Confirms G28.) | 4.5, A.4, WSP-030, tools | T7 A, T8 A (I FAIL) |
| R22 | `check_update_set.py` reports 11 errors (LAY-001!, LAY-006!, SCR-001! for `propertyValues.initiallyCollapsed.script`) on a working `Workspace()` record page, so a copied page can never reach "clean". Checker needs a "copied stock page" mode or must learn these forms. | 4.5, checks, tools | T7 A, T8 A |
| R23 | **Critical.** Fluent `Record()` of `sys_declarative_action_assignment` needs `client_action: ''`, or the build fails (TS2741). Not in the trap list; `to_fluent.py` drops empty fields. | 6.5, tools, G32 | T8 C (I FAIL) |
| R24 | Fluent `data` values must be literals: `'…' + CONST + '…'` fails (TS303); a bare const works. The two-build method breaks when build 1 errors: leave out the placeholder `Record()` and its import on build 1. The `grep FILL_ME` check matches its own comment. | 6.4, 6.5, WSP-019 | T8 C |
| R25 | **Critical.** Portal header colour: `--now-unified-nav_header--background-color` has no effect on a portal page; the header reads `--now-canvas-header-container--background-color`. Primary keys work on Portal App Shell `1e3d29d9…` (not only the deprecated shell P96 names). Settles part of G35. | 4.9, P96, A.9, THM-001! | T9 A, T9 C (R FAIL) |
| R26 | Settled: `Acl()` with no extra fields builds `active` true, `admin_overrides` true, `decision_type` allow (G33). The same path in `/now/` and `/x/906694/` never clashes (G12, R3). | 6.3, ID-006! | T7–T9 |
| R27 | B check steps: open the editor by `/now/builder/ui/edit/experience/<registry>/<route>/<screen>` (read-only, no app switch); `/now/builder/ui/experience/<app config>` stays blank; first open of a workspace record page takes 40–90 s. After a Save the editor keeps a "Leave site?" guard for about 10 minutes. | 14, CHK | T7–T9 |
| R28 | T8 path A takes its record page from the T8 path C install, so path A fails if path C fails. Path A needs its own page source. | 4.5 | T8 |
| R6 | Path A read-back commands use `npx now-sdk`, which needs a project or a global install that a path A user does not have. | CHECKS_AFTER_APPLY, 14.2 | T4–T6 |
