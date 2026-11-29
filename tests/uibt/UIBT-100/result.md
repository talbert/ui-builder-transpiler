# UIBT-100: the worked example page of chapter 4, section 4.19

**Status: PASS.** Letters Q, R, B (Table API) and I, Q, R, B (update set XML) ran. S, F, N not run. dev435256, UI Builder 30.1.12, 2026-11-28 about 14:25 to 14:40 Denver.

## What was written
- `gen_t100.py` builds the page of sections 4.19.8 and 4.19.9 word for word: 2 root nodes (Heading with a `CONCAT` formula, Button), 1 data resource (Look Up Records, `incident`, `active=true`, limit 100), 1 client state parameter `isLoading`, 1 client script, 3 event targets (`CLIENT_SCRIPT`, `DATABROKER_OP` `REFRESH`, `EVENT` set state). The nodes have the 9 keys of the chapter, with `"preset": null` and `"styles": null`. The JSON text is compact, as in the listing.
- The other rows (app config, registry, 2 page properties, screen collection, route, screen, test values) are copies of "UIBM Gen C" under new sys_ids.
- Only these things differ from the chapter text: the two made-up sys_ids (real ones are used), the names ("UIBM T100 Home default", "UIBM T100 Start refresh").
- `records.json`: the 10 Table API bodies, path `uibm-t100`. `out/uibm-t100x.xml`: the same 10 rows under new sys_ids plus the route ACL pair, path `uibm-t100x` (12 rows). `rows-xml-variant.json` holds the rows of the XML file.

## Table API run (`uibm-t100`)
- All 10 POSTs returned 201.
- Q (`rows-after-insert.json`): every field equals what was sent, except the known Table API effects: the JSON fields of `sys_ux_macroponent` were stored again with sorted keys and indent 4 (same JSON), and `sys_ux_macroponent.required_translations` got the key `"code": ""`.
- R, `/now/uibm-t100/home`, steps of section 4.19.11:
  1. to 3. Page title "UIBM T100 Home | UIBM T100 | ServiceNow". Heading "Open incidents: 100" (the instance has more than 100 active incidents; the limit caps it). Button "Refresh", enabled.
  4. to 6. A sampler read the `disabled` property of the button every 5 ms. After the click the button was disabled, and it was enabled again 168 ms later. The heading still read "Open incidents: 100". No console error.
- B: the editor URL `/now/builder/ui/edit/experience/<registry>/<route>/<screen>` opened with no repair prompt and no console error. Content tree: Body > Heading 1, Button 1. Data resources: "Look Up Records 1". Client scripts: "UIBM T100 Start refresh". The canvas showed "Open incidents: 100" and the button. Save stayed disabled. No node was selected, so the Events tab was not opened.

## Update set run (`uibm-t100x`)
- I: upload at `/upload.do?...sys_remote_update_set`, retrieved set "UIBM T100X worked example 4.19" `6aacb7349daf324b82fc64699f5862eb`. Preview: "Success! - Succeeded in 1 Second", state Previewed, Collisions 0, Total 12. Commit: "Update set committed - Succeeded in 1 Second". Local update set `110e45d283b41710d6401665eeaad3a8` (complete).
- Q (`rows-after-commit.json`): all 10 rows exist and every field has exactly the text of the payload. The compact JSON text stayed compact. `required_translations` stayed `[{"message":"Refresh","comment":""}]`. The ACL `now.uibm-t100x.*` `23b6719fddc15c54d60c4096c1ff3875` exists.
- R, `/now/uibm-t100x/home`: heading "Open incidents: 100"; button enabled; after the click the button was disabled at 132 ms and enabled again at 1334 ms. Two `databroker` calls in the page (first load and the refresh).
- B: the editor opened with no repair prompt and no console error; same tree as above. The experience page shows Roles "canvas_user".

## Open points settled

Line numbers in the column "Place" are the ones of `tests/uibt/UNSURE-BACKLOG.md` (made 2026-11-28). The chapters were edited after that, so find the place by its section name.
| Place | Statement in the monograph | What the test showed | Settled |
|---|---|---|---|
| ch04 4.18 Open questions (lines 3895, 3900); 4.19.1 (line 3922) | "Whether the page of section 4.19 imports and opens as written." / "No test has imported this page yet." | The page works as written on both write paths. It runs, and it opens in UI Builder with no repair prompt. | yes |
| ch04 4.19.1 (line 3921) | "We put this page together from real pieces. We did not get it from UI Builder as one record." | Still true as a statement of origin, but the assembled record is now proven to work. No UI Builder Save was pressed, so the test does not show what UI Builder would write for the same page. | partly |
| ch04 4.19.11 | "We expect `sn_uxf.DATA_FETCH_SUCCEEDED` after a `REFRESH`. [UNSURE]" | Proven: the button became enabled again after each refresh, and only the `DATA_FETCH_SUCCEEDED` handler sets `isLoading` to `false`. | yes (extra) |

## Deviations from the chapter
None in the page JSON. Notes:
- Node with `"styles": null` and `"preset": null` renders and opens in the editor.
- `description: null` in a state entry is accepted.
- On the Table API path the instance adds `"code": ""` to each `required_translations` entry (already known from UIBT-40).

## sys_ids
| Table | `uibm-t100` (Table API) | `uibm-t100x` (update set) |
|---|---|---|
| `sys_ux_app_config` | `313e72dbb0ec0ba3a91b9251f4524588` | `2d080ad701fa1a577ddab44be0aac203` |
| `sys_ux_page_registry` | `0c9e20d8979c21c12f4aae476e8d5d83` | `d059c9c541446990000f41dd788835e0` |
| `sys_ux_page_property` | `2a3a7125ef4586190a77ae4512139ac2`, `51a8d36df237652c8aa50a589186ee7e` | `de3962c4c8bf5aea141832cbc9561b79`, `8c36a26dbeda214fcb457c2f037e287d` |
| `sys_ux_screen_type` | `f7b11b7ca8d198b8effa2ca03ec9a1c2` | `a78ef6375b1d6652b7b4a16c99b345c0` |
| `sys_ux_app_route` | `532c332f5df3fbe98b659493f055efd5` | `70915a05cafe1e4a2f158b73078e71bd` |
| `sys_ux_macroponent` | `d0ba8193c7a6e8ae4ff715f3362523b3` | `616e322b946532580e4c3cc82d62d533` |
| `sys_ux_client_script` | `e8125e65bf16c00fc08677c3435229ac` | `eed17ee8d35f197cc4e9c7b9c45b0075` |
| `sys_ux_screen` | `f7bdfbb63b40aa196779bd70840b8d0a` | `61dd7e19c4a1e186bf7d9000c9dc6061` |
| `sys_uib_screen_test_values` | `a51f6ccecdae2c6f7c149a0e445a5ab6` | `1e6cd1b4a3d53e49d8320ca442a8cc46` |
| `sys_security_acl`, `sys_security_acl_role` | route ACL not created | `23b6719fddc15c54d60c4096c1ff3875`, `ce5393c387a1c64cdbe45b60a0245e3f` |
| `sys_remote_update_set`, `sys_update_set` | | `6aacb7349daf324b82fc64699f5862eb`, `110e45d283b41710d6401665eeaad3a8` |
