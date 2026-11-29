# UIBT-104: which business rules and defaults act on an update set commit

**Status: PASS** (five clear answers). Letters I, Q, R ran. B, S, F not run. dev435256, 2026-11-28 about 15:00 to 15:05 Denver.

## Method
`gen_t104.py` writes one update set file per question. Each file is the set C page of test UIBT-23-XML ("UIBM Gen C" under new sys_ids and a new path) with **one** change. Import: upload at `/upload.do` (retrieved update set), **Preview Update Set**, **Commit Update Set**, as in UIBT-23-XML. After each step the state and the rows of `sys_update_preview_problem` and `sys_update_preview_xml` were read. `ids.json` holds every sys_id; `rows-<x>.json` holds the source rows.

| File | Path | The one change | Rows |
|---|---|---|---|
| `out/uibm-t104a.xml` | `uibm-t104a` | plus one `sys_ux_applicability` row "UIBM T104A Audience" whose payload has no `api_name` element | 13 |
| `out/uibm-t104b.xml` | `uibm-t104b` | no `required_translations` element on the page macroponent (it has the translatable label "Count") and on the two page property rows; `chrome_header` has three `{"translatable":true,"message":…}` labels | 12 |
| `out/uibm-t104c.xml` | `uibm-t104c` | every element with a non-empty dictionary default left out (20 elements on 7 tables, list in `omit-c.json`) | 12 |
| `out/uibm-t104d.xml` | new sys_ids, title "UIBM T104D" | `sys_ux_page_registry.path` = `uibm-t104a`, which exists after file a; no ACL pair | 10 |
| `out/uibm-t104e1.xml` | `uibm-t104e` | the ACL is route-level: `now.uibm-t104e.home` (type `ux_route`, `read`, role `canvas_user`) | 12 |
| `out/uibm-t104e2.xml` | same route sys_id | only the `sys_ux_app_route` row again, with `route_type` `start`. `update_guid_history` names the guid of e1 (script `../UIBT-00e/add_history.py`) | 1 |
| `out/uibm-t104f1.xml` | `uibm-t104f` | control for e: the same as e1. The rename was then done with a Table API `PATCH` (`records-f-patch.json`) | 12 |

## Preview and commit
| File | Retrieved set | Preview | Commit |
|---|---|---|---|
| a | `fa1013ca665a3d3fa3ca31f60e53784b` | previewed, 0 problems, 13 rows `commit` / `insert` | committed |
| b | `90e20845981bfd6b804bf5e84036166e` | previewed, 0 problems, 12 `insert` | committed |
| c | `561bd3637b3ba110ad0ac0592ee30189` | previewed, 0 problems, 12 `insert` | committed |
| d | `51d8fe61869c3ec221895f7b050e758d` | previewed, **0 problems**, 10 `insert` | **committed** ("Update set committed - Succeeded in 1 Second") |
| e1 | `fcf5eed49d925a8f3db20efa53d99938` | previewed, 0 problems, 12 `insert` | committed |
| e2 | `82e65c0708e987b01bd89557694beca2` | previewed, 0 problems, 1 row `commit` / `update` | committed |
| f1 | `63b15e3b23ac6e2fbc68379416bb64bb` | previewed, 0 problems, 12 `insert` | committed |

## Stored rows
**a. `sys_ux_applicability.api_name`: the commit filled it.** Row `413ad38d8d350b299259cd7fddccfceb`: `api_name` = `global.UIBM T104A Audience`, `sys_mod_count` 0 (`rows-a-audience-after-commit.json`). So this field is not like `sys_ux_data_broker.api_name`, which stays empty on a commit.

**b. `required_translations`: the commit did not fill it.** `sys_ux_macroponent.required_translations` = empty. `sys_ux_page_property.required_translations` = empty (the value holds three translatable labels). The page still renders ("Clicks: 0", button "Count") for an English user.

**c. Dictionary defaults: the commit did not apply them.** (`rows-c-after-commit.json`)

| Field left out | Dictionary default | Stored after the commit |
|---|---|---|
| `sys_ux_app_config.active` | `true` | `false` |
| `sys_ux_app_config.disable_auto_reflow`, `.encode_query_string` | `false` | `false` |
| `sys_ux_app_config.landing_path` | `home` | empty |
| `sys_ux_app_route.order` | `0` | empty |
| `sys_ux_client_script.script_api_version` | script, gives `2.0.0` | empty |
| `sys_ux_client_script.target`, `.type` | `macroponent`, `default` | empty |
| `sys_ux_macroponent.disable_auto_reflow` | `false` | `false` |
| `sys_ux_macroponent.keyboard_shortcuts`, `.style_config` | `{}` | empty |
| `sys_ux_macroponent.schema_version` | script, gives `1.0.0` | empty |
| `sys_ux_page_property.order` | `1000` | empty |
| `sys_ux_page_property.sys_domain` / `.sys_domain_path` | `global` / `global` | `global` / **`/`** |
| `sys_ux_page_registry.active` | `true` | `false` |
| `sys_ux_screen.active` | `true` | `false` |
| `sys_ux_screen.order` | `0` | empty |
| `sys_ux_screen.sys_domain` / `.sys_domain_path` | `global` / `/` | `global` / `/` |

A boolean with no element reads `false`, also when its default is `true`. Text, integer and JSON fields stay empty. Only the two domain fields got a value, and `sys_domain_path` got `/` on both tables, not the dictionary default of `sys_ux_page_property`. Runtime: `/now/uibm-t104c/home` shows "Page not found" (the registry row is not active).

**d. "Enforce unique URL path": the commit did not run it.** After the commit two `sys_ux_page_registry` rows have `path` = `uibm-t104a`: `7758ca9d181fd41498dd1ad0cebaba09` (UIBM T104A) and `d811bf5dd8a07144ba656f9a2bdc68c2` (UIBM T104D), both active. Before the commit `/now/uibm-t104a/home` had the title "UIBM T104A Home | UIBM T104A"; after it the same URL has the title "UIBM T104D Home | UIBM T104D". The new row has the higher sys_id (compare UIBT-103: the higher sys_id wins there too). The first experience is now not reachable by URL.

**e. "Update Ux Route ACLs": the commit did not run it.** After e2 the route row `75b65ed602b09d758ee982824a557c75` has `route_type` `start`. The ACL `2f5e05d460511346ba0d3c13ba68fabc` still has the name `now.uibm-t104e.home` (`sys_mod_count` 0). Runtime as admin: `/now/uibm-t104e/start` renders the page; `/now/uibm-t104e/home` shows "Not found".

**f. Control: a Table API update does run the rule.** `PATCH sys_ux_app_route/0ddabbd7aa8e517ed53211011913470f` with `route_type` `start` returned 200. The ACL `c9907f96b2c28f04610716183549df1e` then had the name `now.uibm-t104f.start` and `sys_mod_count` 1. No elevated role was needed for that.

## Open points settled

Line numbers in the column "Place" are the ones of `tests/uibt/UNSURE-BACKLOG.md` (made 2026-11-28). The chapters were edited after that, so find the place by its section name.
| Place | Statement in the monograph | What the test showed | Settled |
|---|---|---|---|
| ch03 3.15 `sys_ux_page_property`, "`required_translations`" (line 1439) | "Whether an update set commit fills the field is not tested." (`sys_ux_page_property.required_translations`) | A commit does not fill it. With the element left out the field is empty; with `[ ]` written it stays `[ ]` (test UIBT-103, experience c). Write the full list. | yes |
| ch14 14.17 "What stays UNSURE", "All cases" (line 1307) | "Whether an update set commit or a Fluent install runs the business rule 'Enforce unique URL path'." | A commit does not run it. The preview shows no problem, the commit succeeds, and the newer row takes over the URL. A generator must check the path itself. A Fluent install was not tested. | yes for a commit; Fluent install still open |
| ch15 15.16.2 rule 14 (line 1572) | "No test shows that it runs on an update set commit." (rule "Update Ux Route ACLs") | It does not run on a commit. The route was renamed and the ACL kept the old name. It does run on a Table API update (control f). | yes |
| ch16 16.3.6 (line 469) | "So these two before-insert business rules did not act on the commit. We did not test other business rules." | Two more rules tested, one before insert ("Enforce unique URL path") and one after update ("Update Ux Route ACLs"): neither acted on a commit. The fill of `required_translations` did not happen either. Four of four rules tested do not act. | partly (four rules, not all 133) |
| ch18 18.3.4 "Default values" (line 284) | "Whether a commit fills a default that is not empty was not tested." | A commit fills no dictionary default (20 fields tested). Booleans read `false`. | yes |
| ch18 18.3.4 "Business rules" (line 285) | "Other rules were not tested." | See the ch16 row. | partly |
| ch18 18.6 "Set by" legend, letter D (line 418) | "The import tests did not check which non-empty defaults an XML commit fills." | None. "Write it anyway" is now a need, not a caution: without `active` the experience is "Page not found". | yes |
| ch18 18.6.5 (line 1264) | "It is not known whether an update set commit fills it." (`sys_ux_applicability.api_name`) | A commit fills it: `global.UIBM T104A Audience`. | yes |
| ch18 18.8 (line 1851) | "The other rules were not tested for a commit." | See the ch16 row. The safe rule of the chapter ("assume that a commit runs none of them") held in every case. The one field that the commit filled, `sys_ux_applicability.api_name`, is harmless to write. | partly |
| ch18 18.8.1 table (line 1998) | "`sys_ux_applicability.api_name` \| Update set commit: Not tested. Write it." | Filled by the commit. | yes |
| ch18 18.12 question 2 (line 2371) | "The other rules were not tested." | See the ch16 row. | partly |

## Deviations and new facts for the monograph
| Where | Chapter text | What was seen |
|---|---|---|
| ch16 16.21 question 18 | "Why does `sys_domain_path` hold `/` on 28 `sys_ux_page_property` rows" | A commit of a payload with no `sys_domain_path` element stores `/`, not the dictionary default `global`. That is one way such rows arise. |
| ch14 14.7 | the form and UI Builder cannot save two experiences with the same `path` | An update set can. The URL then goes to one of them (here the row with the higher sys_id), with no warning. |
| ch15 15.16.2 | the rule runs "on an interactive update" | It also runs on a Table API update. |

## Records created
All rows are in `ids.json`: six experiences (a to f) with 10 rows each, 5 ACL pairs (a, b, c, e, f), one audience row (a), 7 retrieved update sets and their local update sets. Changed after creation: route `75b65ed602b09d758ee982824a557c75` (by file e2), route `0ddabbd7aa8e517ed53211011913470f` and ACL `c9907f96b2c28f04610716183549df1e` (by the Table API control).
Left in an odd state on purpose: two experiences on the path `uibm-t104a`; experience c is inactive.
