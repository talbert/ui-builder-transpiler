# UIBT-103: page property rows: the smallest set and name clashes

**Status: PASS** (every question got an answer; one answer is not what the backlog expected). Letters Q, R, B ran; I ran for experience c. S, F not run. dev435256, UI Builder 30.1.12, 2026-11-28 about 14:50 to 15:00 Denver.

## What was written
`gen_t103.py` (three runs: no argument, `round2`, `round3`). Each experience is set A + set B: app config, registry, screen collection, route, page macroponent with one Heading, screen. No test values row, no ACL.
"ws" = Workspace App Shell inside Unified Navigation. "portal" = Portal App Shell (Deprecated) `b66bf1075b31101016fd7c1bf481c7a7` with `parent_app` `c4b650c2c702201072b211d4d8c260a4`; this shell shows the values of `chrome_header` (test UIBT-10), so the winning row is easy to see: each `chrome_header` value has a menu child with a label such as "UIBM T103 ORDER2000 Home".

| Exp. | Path | Shell | Page property rows | File |
|---|---|---|---|---|
| a | `uibm-t103a` | ws | none | `records-a.json` |
| b | `uibm-t103b` | portal | none | `records-b.json` |
| c | `uibm-t103c` | portal | `chrome_header`, `chrome_footer` with an **empty `unique_name`** (by update set: a Table API insert would fill the field) | `out/uibm-t103c.xml`, `rows-c.json` |
| d, e | `uibm-t103d`, `-e` | portal | two `chrome_header` rows, `order` 100 and 2000 (d: the 100 row made first; e: the 2000 row made first) | `records-d.json`, `records-e.json` |
| f, g | `uibm-t103f`, `-g` | portal | two `chrome_header` rows with `order` 1000: one Global, one in scope `x_906694_tt10` (f: Global first; g: scoped first) | `records-f.json`, `records-g.json` |
| h, i | `uibm-t103h`, `-i` | ws | none. Two `sys_ux_app_route` rows with `route_type` `home`, `order` 0 and 100 (h: the 0 row first; i: the 100 row first), each with its own page | `records-h.json`, `records-i.json` |
| j | `uibm-t103j` | portal | Global row with a low sys_id (`1…`), scoped row with a high sys_id (`f…`), same `order` | `records-round2.json` |
| k | `uibm-t103k` | portal | two Global rows, same `order`; the row made first has the high sys_id | `records-round2.json` |
| l | `uibm-t103l` | portal | low sys_id with `order` 2000, high sys_id with `order` 100 | `records-round3.json` |
| n, o | `uibm-t103n`, `-o` | ws | two `home` routes: low route sys_id against high route sys_id; n: orders 0 / 100, o: orders 100 / 0 | `records-round3.json` |

All Table API calls returned 201 (64 + 16 + 28 POSTs) and one PATCH returned 200. Update set c: retrieved set `4c2c82eb663ef1e9a440c43a57b53109`, preview `previewed` with 0 problems (8 rows `commit` / `insert`), commit `committed`.

## Q
- The Table API filled `unique_name` on every row it inserted. Two rows with one `name` on one page got **the same** `unique_name` (`global.<registry>.root.global.chrome_header`). The instance accepted both: the field is not unique.
- The scoped rows have `sys_scope` `8d3077db83e41310d6401665eeaad336` and `unique_name` `x_906694_tt10.<registry>.root.global.chrome_header`.
- The two rows of c kept `unique_name` empty after the commit, and `required_translations` stayed `[ ]` although the header value has three translatable labels (see UIBT-104).
- Files: `page-properties-after-runtime.json`, `page-properties-final.json`.

## R
| Exp. | What the page showed |
|---|---|
| a | "UIBM T103A page" inside Unified Navigation. Works with no page property row. |
| b | "UIBM T103B page" under a portal header (`sn-canvas-header`) with no menu and no footer. Works with no page property row. |
| c | Header menu item "UIBM T103 C Home", a search box, and a `footer` element. So rows with an empty `unique_name` take full effect. |
| d | "UIBM T103 ORDER2000 Home" |
| e | "UIBM T103 ORDER2000 Home" |
| f | "UIBM T103 GLOBAL Home" |
| g | "UIBM T103 GLOBAL Home" |
| h | heading "UIBM T103H ROUTE ORDER 0" |
| i | heading "UIBM T103I ROUTE ORDER 0" |

Round 1 looked like "the highest `order` wins", "Global wins" and "the lowest route `order` wins". But in all six cases the winning row also had the **higher sys_id** (by chance: the ids were random). Rounds 2 and 3 used chosen sys_ids to tell the causes apart.

| Exp. | Rows | Winner |
|---|---|---|
| d again | the low-id row patched to `order` 3000 | still "ORDER2000" (the high-id row) |
| j | Global low id, scoped high id | "UIBM T103 SCOPED-HIGHID Home" |
| k | first-made row with high id, second row with low id | "UIBM T103 FIRST-HIGHID Home" |
| l | low id with `order` 2000, high id with `order` 100 | "UIBM T103 HIGHID-ORDER100 Home" |
| n | low-id route `order` 0, high-id route `order` 100 | heading "… ROUTE HIGHID ORDER 100" |
| o | low-id route `order` 100, high-id route `order` 0 | heading "… ROUTE HIGHID ORDER 0" |

**Result: `order` did not decide anything.** For two `sys_ux_page_property` rows with one `name` on one experience, the row with the higher sys_id won in 9 of 9 cases, whatever its `order`, its scope or its creation time. For two `sys_ux_app_route` rows with one `route_type` on one app config, the row with the higher sys_id won in 4 of 4 cases, whatever its `order`. The likely cause is a read in sys_id order where the last row replaces the earlier one; the test does not show the cause.

## B
- a: the experience page and the editor opened with no repair prompt and no console error. **Opening it wrote two rows**: `chrome_header` `258299de83f41710d6401665eeaad391` and `chrome_footer` `ed8299de83f41710d6401665eeaad395` with the default values, `order` 1000 and a filled `unique_name` (created 14:57:25 Denver, the moment of the visit).
- b: the same. UI Builder wrote `chrome_header` `9592551283381710d6401665eeaad3c2` and `chrome_footer` `1992551283381710d6401665eeaad3d3`.
- c: the Experience settings page opened. UI Builder wrote no new row and did not change the two rows with the empty `unique_name`. So it finds the rows by `page` and `name`, not by `unique_name`.
- d to o were not opened in UI Builder.

## Open points settled

Line numbers in the column "Place" are the ones of `tests/uibt/UNSURE-BACKLOG.md` (made 2026-11-28). The chapters were edited after that, so find the place by its section name.
| Place | Statement in the monograph | What the test showed | Settled |
|---|---|---|---|
| ch03 3.20 "The smallest set that works" (line 2857) | "Whether the experience opens without the page properties is not tested." | It runs and opens in UI Builder, on both shells. The smallest set is 6 rows (set A without the two page properties, plus the page). The first visit in UI Builder then adds the two default rows by itself. | yes |
| ch03 3.21 question 14 (line 2972) | "Without the two page properties: not tested." | Same answer: it opens. | yes |
| ch03 3.21 question 5 (line 2963) | "Does `sys_ux_page_property.unique_name` need a value? … No harm seen; not proven for every use." | Rows with an empty `unique_name` gave the header menu, the search box and the footer at runtime, and UI Builder used them and added no second row. Not tested: route-level properties, and a later Save of the settings page. | partly (stronger than before) |
| ch09 9.3.3 (line 379); ch14 14.6.3 (line 576); ch18 18.6.5 (line 1245) | "Whether an empty `unique_name` causes harm later is not known." | No harm at runtime or on a UI Builder visit. Also new: `unique_name` is not unique. Two rows with one name on one page get the same value from the business rule. | partly |
| ch14 14.11 (line 998); ch14 14.17 "What stays UNSURE", Case C (line 1296) | "No source shows how the platform orders two page properties with one name from different scopes." / "Whether the `x_` `chrome_footer` row on Service Operations Workspace takes effect" | The scope does not decide and `order` does not decide. In every case the row with the higher sys_id won (Global over scoped, and scoped over Global). So a stray `x_` row does take effect when its sys_id is higher than the sys_id of the real row. The Service Operations Workspace rows themselves were not touched; compare their two sys_ids to know which one is live. | yes for the rule on this instance; partly for SOW |
| ch18 18.7.9 (line 1816) | "`sys_ux_page_property.order`: Not known." | No effect on which of two rows with one name wins (cases d after the patch, and l). No other effect was seen. | yes (it does not break ties) |
| ch18 18.7.9 (line 1817) | "`sys_ux_app_route.order`: Not known." | No effect on which of two routes with one `route_type` wins (cases n and o). What the field is for is still not known. | partly |

## Deviations and new facts for the monograph
| Where | Chapter text | What was seen |
|---|---|---|
| ch14 14.11 | UI Builder writes default chrome page properties "if the experience lacks them" | Confirmed for a generated experience with no rows. It did not act when rows with an empty `unique_name` were there. |
| ch18 18.7.9 | lists `order` fields with a direction | For these two tables the tie between equal names is broken by sys_id, not by `order`. A generator must never write two rows with one name; if a clash exists, the higher sys_id is live. |
| ch14 14.6.3 | `unique_name` pattern | The business rule gives the same `unique_name` to two rows of one name; the insert is not refused. |

## sys_ids
All ids are in `ids.json` (registry, app config, screen collection, route, screen, macroponent, page property rows per experience). Registries: a `f86db1799b8a94227060e333f5e97d85`, b `4bf8b5d2cfb5069c86032d10cd00b58c`, c `af35bf31b69248f6a8038b5d116b82ea`, d `2bdbefa7f578d1308a3dea20efb71911`, e `7190f4b336716ae9c3757f8037edd6ac`, f `5719e80bfd88b90c0ee03b444a585ee1`, g `9ac43a80d91918421980dcecfbd3ecb3`, h `6105ff46f7023bede79396672740fc0d`, i `3549de006c70767f2818829c033b28ec`; j, k, l, n, o: see `ids.json`. Update set c: `sys_remote_update_set` `4c2c82eb663ef1e9a440c43a57b53109`.
Rows that UI Builder made by itself: the four page property rows named under B.
Scoped rows (scope TT10 Scoped Test, `x_906694_tt10`): `48adeb8e22fcd218aaa2ff80fbb43ed6`, `d92e3e284ae3395cf9798ea269eb6a04`, `fcd2b6ae674f2039eb93aa970a7b9310`. They have the name `chrome_header` and no "UIBM" in a name field; their `page` is a UIBM T103 experience.
