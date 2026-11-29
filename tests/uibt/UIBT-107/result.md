# UIBT-107: sets D to G and the theme logo as update set XML; checks S and N for set C

**Status: PASS** (the set D / form action part moved to UIBT-114). Letters: I, Q, R for four files; S, B and N for set C. F not run.
dev435256, UI Builder 30.1.12, 2026-11-28 about 15:15 to 15:30 Denver, batch K-backlog2, user `admin`.

## What was written
`gen_t107.py` reads `src.json` (the working rows of the earlier tests, read live with `now-sdk query -a pdi`), gives every row a new sys_id, renames the texts and writes one update set file for each source test. The wrapper code is the one of `tests/import/gen.py` (through `_K-backlog2/klib.py`).

| File | Source test | Rows | New names |
|---|---|---|---|
| `out/uibm-t107a.xml` | UIBT-55 dashboard (set E) | 10: `par_dashboard`, `par_dashboard_tab`, `par_dashboard_canvas`, 2 `par_dashboard_widget`, `par_dashboard_visibility`, `par_dashboard_permission`, `sys_ux_screen_type`, `sys_ux_app_route`, `sys_ux_screen` | "UIBM T107A ...", route `uibm-t107a` in "UIBM T50 Workspace" |
| `out/uibm-t107b.xml` | UIBT-58b list action (set F, List model) | 10: `sys_ux_event`, `sys_ux_screen_type`, `sys_ux_app_route`, `sys_ux_macroponent`, `sys_ux_client_script`, `sys_ux_screen`, `sys_declarative_action_payload_definition`, `sys_declarative_action_assignment`, `sys_ux_m2m_action_assignment_action_config`, `sys_ux_addon_event_mapping`. The rows that the platform made for UIBT-58b (2 payload field rows, 1 payload mapping row) were left OUT. | "UIBM T107B ...", event `UIBM_T107B_LIST_CLICKED`, route `uibm-t107b` |
| `out/uibm-t107c.xml` | UIBT-65 EVAM page | 11: the 7 EVAM rows + screen collection, route, page, screen | "UIBM T107C ...", route `uibm-t107c` |
| `out/uibm-t107d.xml` | UIBT-63 portal experience with theme and logo (set G1) | 11: `sys_ux_app_config`, `sys_ux_page_registry` (empty `parent_app`), `sys_ux_screen_type`, `sys_ux_app_route`, `sys_ux_screen`, `sys_ux_theme`, `sys_ux_theme_asset`, `sys_ux_theme_m2m_asset`, `m2m_app_config_theme`, route ACL pair `now.uibm-t107d.*` | "UIBM T107D ...", path `uibm-t107d` |

The logo: the payload of the `sys_ux_theme_asset` row carries three more elements after the record element, in the same `record_update` element. This is the shape of the local `sys_update_xml` row that the instance wrote for the asset of UIBT-63:
```
<record_update sys_domain="global" table="sys_ux_theme_asset">
  <sys_ux_theme_asset action="INSERT_OR_UPDATE"> ... </sys_ux_theme_asset>
  <sys_attachment action="INSERT_OR_UPDATE"> average_image_color, chunk_size_bytes 700000, compressed true, content_type image/svg+xml,
      file_name, hash (SHA-256 of the file), image_height, image_width, size_bytes 296, size_compressed 227, state pending,
      sys_created_by/on, sys_id, sys_mod_count, sys_updated_by/on, table_name sys_ux_theme_asset, table_sys_id = asset </sys_attachment>
  <sys_attachment_doc action="INSERT_OR_UPDATE"> data (base64), length 16, position 0, sys_attachment, sys_created_by/on, sys_id </sys_attachment_doc>
  <sys_attachment_doc action="INSERT_OR_UPDATE"> data (base64 of the gzip stream), length 292, position 1, ... </sys_attachment_doc>
</record_update>
```
The attachment and both doc rows got new sys_ids and the new file name `uibm-t107d-logo.svg`. The `data` texts are those of UIBT-63 (same image).

Set C: `records-s.json` (copy of "UIBM Gen C", path `uibm-t107s`) and `records-n.json` (same, path `uibm-t107n`, WITHOUT the `sys_ux_client_script` row; the button still has its `CLIENT_SCRIPT` target). Both by Table API, all POSTs 201.

## I: load, preview, commit
All four files were sent to `/sys_upload.do` from the page `upload.do` (the form's own hidden fields plus the file, by `fetch`). Preview and commit were started with the same Ajax calls that the buttons "Preview Update Set" and "Commit Update Set" make (`UpdateSetPreviewAjax` `preview`; `com.glide.update.UpdateSetCommitAjaxProcessor` `validateCommitRemoteUpdateSet` then `commitRemoteUpdateSet`).

| File | Retrieved set | Preview problems | Commit | Local update set |
|---|---|---|---|---|
| a | `e63e5350f21e90a228bf84bf5de59e17` | 0 | committed | `3848999e83381710d6401665eeaad3b0` |
| b | `c7234f98d6fbc399e78a0b3fd193f7ca` | 0 | committed | `9a481d9e83381710d6401665eeaad3ec` |
| c | `f4182db7ea2934752e88359334098549` | 0 | committed | `7f48dd9e83381710d6401665eeaad3b7` |
| d | `8d41285fa10cdc65c11294cc714cee63` | 0 | committed | `495851de83381710d6401665eeaad30d` |

## Q (`rows-after-commit.json`)
- All 42 rows exist and every field equals the payload. No field was changed by the instance.
- d: `sys_ux_page_registry.parent_app` stayed empty (the rule "Enforce default parent app on creation" did not run on the commit).
- d: `sys_attachment` `41a5c1bfcd27560ed222ddaab98c5253` exists with `table_name` = `sys_ux_theme_asset`, `table_sys_id` = the new asset, `state` = `available` (the payload said `pending`), `sys_mod_count` 1. Two `sys_attachment_doc` rows exist (position 0 length 16, position 1 length 292).
- b: the platform made NO `sys_declarative_action_payload_field` row and NO `sys_declarative_action_payload_mapping` row on the commit. `sys_declarative_action_assignment.specificity` = 21 (as written).

## R
| File | URL | Seen |
|---|---|---|
| a | `/now/uibm-t50/home/params/sys-id/20f5a91d4d025a7b8e18e06e314d9fbd/edit/false` | Title "UIBM T107A Dashboard", heading "UIBM T107A Heading text", donut "UIBM T107A Active incidents by priority" (135). |
| a | `/now/uibm-t50/uibm-t107a` | The route works, but it opens "UIBM T55 Dashboard B". Cause: the literal `sysId` in the copied screen is the id of dashboard B of UIBT-55, and that dashboard was not in the copy. Not a fault of the import. |
| b | `/now/uibm-t50/uibm-t107b` | List "UIBM T107B incidents" (30). One row selected, "More Actions" lists "UIBM T107B List Event". A click shows the alert `UIBM T107B event handled: {"sysIds":"42afc55e...","table":"incident","__uxfCompositionElId":"7dcbeda5..."}` and the console line "UIBM T107B handler payload ...". So the chain works with no payload field rows and no payload mapping row. |
| c | `/now/uibm-t50/uibm-t107c` | Title "UIBM T107C EVAM Page", 6 `now-card-evam-record` cards. |
| d | `/now/uibm-t107d/home` | The header image has `src` `/uxta/779ed3b466acfa1530c3d2e39922877e.assetx` (the new asset), natural size 220 x 48, loaded. A `fetch` of that URL: 200, `image/svg+xml`, 296 characters. |

Only `admin` opened the pages.

## Set C: check S (page `uibm-t107s`)
- R before: three clicks gave "Clicks: 3".
- B: the editor opened with no repair prompt. Content tree Body > Heading 1, Button 1; "Look Up Records 1"; "UIBM T107S Count click".
- S: I selected Button 1. The preset picker opened by itself; I pressed Cancel. Save was then enabled though nothing was changed. I pressed Save.
- Diff (`rows-s-after-save.json`), only two rows changed (`sys_mod_count` 1):
  - `sys_ux_macroponent.composition`, node `button_1` only: new key `preset` = `null`; nine new `propertyValues`: `active` false, `animatedIcon` null, `configAria` null, `disabled` false, `icon` null, `landmark` null, `size` "md", `variant` "secondary", `tooltipContent` = `TRANSLATION_LITERAL` with the message "Enter a label". The Heading node (never selected) did not change.
  - `sys_ux_macroponent.required_translations`: one more entry, "Enter a label" (the placeholder text of the tooltip field became a stored message).
  - `sys_ux_macroponent.bundles`: empty -> `[]`.
  - `sys_ux_screen.event_mappings`: empty -> `[]`.
  - No new `sys_uib_screen_test_values` row (one was in the copy).
- All other rows: untouched.

## Set C: check N (page `uibm-t107n`, client script row left out)
- The page renders "Clicks: 0" and the button "Count".
- Five clicks: the heading stays "Clicks: 0". Each click still sends one `databroker` request: the second target of the same handler (`DATABROKER_OP` `REFRESH`) runs. No error message on the page.
- So a `CLIENT_SCRIPT` target whose row is missing fails silently and does not stop the next target.
- B for this page was not run.

## Open points settled
| Place | Statement in the monograph | What the test showed | Settled |
|---|---|---|---|
| ch09 section 9.10 (line "The test did not import the rows as an update set. Only `admin` viewed the dashboard.") U-0377 | as quoted | The six `par_dashboard*` rows import as update set XML with 0 preview problems and the dashboard shows in the workspace. Still only `admin` viewed it. | partly |
| ch11, logo paragraph ("The test did not import an asset as update set XML.") U-0455 | as quoted | Imported. The asset payload carries `sys_attachment` and the `sys_attachment_doc` rows as extra elements of the same `record_update`. The logo loads. | yes |
| ch18 18.6 intro ("Sets E and F work when the rows go in through the Table API ... Set G1 with a logo works through ...") U-1079 | as quoted | Set E (dashboard part), set F (List model) and set G1 with the logo also work as update set XML. Set F Form model: see UIBT-114. | yes |
| ch18 18.6.3 ("The notes still record no Save in UI Builder (check S) and no negative test (check N) for set C.") U-1080; 18.13 row UIBT-23 | as quoted | S and N ran (above). | yes |
| ch18 18.6.5 ("Check I did not run, and only `admin` viewed the dashboard.") U-1085 | as quoted | Check I ran and passed. Only `admin` viewed it. | partly |
| ch18 18.6.7 G1 logo paragraph U-1087 | "It wrote the rows through the Table API and the image through the Attachment API." | The same rows and the image go in by update set XML. The image is again served at `/uxta/<sys_ux_theme_asset sys_id>.assetx`. | yes |
| ch18 18.12 question 52 U-1124 | "Does a theme logo import as update set XML with its attachment parts?" | Yes. `state` `pending` in the payload became `available`. | yes |

## Deviations / new facts for the monograph
- 18.6.6: for a List-model `uxf_client_action` the payload field rows and the payload mapping row are NOT needed at runtime. A commit does not make them, and the button works.
- 18.8: one more rule that does not run on a commit: "Enforce default parent app on creation" (`parent_app` stayed empty, which is what set G1 needs).
- 18.6.3: a Save with no edit adds the default property values and `preset` to the SELECTED node only, and adds the tooltip placeholder "Enter a label" as a message.
- 6.x / 18.6.3: a handler whose client script row is missing does nothing and shows nothing; later targets still run.

## sys_ids
Old-to-new id maps of the four files, and the ids of the two set C copies: `ids.json`. Experiences: `uibm-t107d` registry `6cdc99a680f61519d0562b38e6e69b8b`; `uibm-t107s` registry `40dd8b514355fd2b86e3004aca64debf`, page `a68b67d109324a093318221f13048bd1`; `uibm-t107n` registry `cd71b555aa07f76f945bd3f860b010a9`, page `d772418e959d14f1ef306edbdca3a7d1`. Dashboard `20f5a91d4d025a7b8e18e06e314d9fbd`. Asset `779ed3b466acfa1530c3d2e39922877e`, attachment `41a5c1bfcd27560ed222ddaab98c5253`.

Side effects: "UIBM T50 Workspace" has three new routes and one more visible dashboard; its home page now opens "UIBM T107A Dashboard" for `admin` (preference `com.snc.par.dashboards.ui.preferences`). The list action "UIBM T107B List Event" shows in "More Actions" of incident lists in that workspace. Rows on tables with no name field (`par_dashboard_canvas`, `par_dashboard_visibility`, `par_dashboard_permission`, the m2m rows, `sys_attachment`, `sys_attachment_doc`) have no "UIBM" prefix by their nature.
