# UIBT-23-XML

**Status: PASS.** Check letters I, Q, R, B ran. Feature: the working generated page "UIBM Gen C" (set C, section 18.6.3) written as update set XML, imported under new sys_ids and the new path `uibm-t23x`. dev435256, UI Builder 30.1.12, 2026-11-27 about 20:30 Denver (2026-11-28 03:30 UTC).

## How the file was made
- `rows-source-gen-c.json`: the 10 rows of "UIBM Gen C", read with `now-sdk query -a pdi`.
- `gen_t23x.py` (this folder) maps every old sys_id to a new one in every field (also inside `composition` and `unique_name`), renames "UIBM Gen C" to "UIBM T23X" and the path to `uibm-t23x`, and adds the route ACL pair of set A (`sys_security_acl` `now.uibm-t23x.*`, type `ux_route`, operation `read`; `sys_security_acl_role` with `canvas_user`). It reuses the wrapper code of `tests/import/gen.py` (class `Gen`): full `sys_update_xml` rows with `payload_hash` (Java `String.hashCode`, not the platform formula), `update_guid`, `update_guid_history`, `sys_recorded_at`, trailing `sys_translated_text`.
- Command: `python3 gen_t23x.py` -> `out/uibm-t23x.xml` (40 552 bytes, 12 rows) and `out/uibm-t23x.manifest.json` (old-to-new id map).
- Offline check: every payload parses as XML, every JSON field parses, no old sys_id and no "Gen C" text is left.
- JSON text in the payloads is the text the instance stores for Gen C (keys sorted, indent 4; `required_translations` with `code`).

## I: load, preview, commit
1. `/upload.do?sysparm_referring_url=sys_remote_update_set_list.do&sysparm_target=sys_remote_update_set`: the `file_upload` browser tool attached `out/uibm-t23x.xml` to the file input "XML file"; click **Upload**. Retrieved set "UIBM T23X import test" `b6f6f860a859250f6982c76c39fede04`, state `loaded`.
2. Form of the retrieved set, **Preview Update Set**: "Succeeded", state `previewed`, 0 rows in `sys_update_preview_problem`, Collisions 0, Total 12.
3. **Commit Update Set**: "Update set committed - Succeeded in 1 Second", state `committed`. Local update set `d175d1c683389310d6401665eeaad302` ("UIBM T23X import test", complete).
The ACL pair went in with the commit; no elevated role was used (the Table API refuses the same insert with 403).

## Q
`rows-after-commit.json`: all 10 experience rows exist under the new sys_ids. Every field equals the payload (after the id map). `sys_created_on` / `sys_updated_on` = the payload values. `sys_security_acl` `e5be44094fd837b25f5c1eb0124b4982` (`now.uibm-t23x.*`, active, type `ux_route`, read) and `sys_security_acl_role` `ceee30f70093ade475557cc3629837ba` (`canvas_user`) exist.

## R
`/now/uibm-t23x/home`: page title "UIBM T23X Home | UIBM T23X | ServiceNow"; H1 "Clicks: 0" and the button "Count". Two clicks -> "Clicks: 2". Network: `POST /api/now/uxf/databroker/exec/macroponent` 200 on load and `/api/now/uxf/databroker/exec` 200 for each click. No console error.

## B
- Experience page: URL path `/now/uibm-t23x/`, scope Global, App shell "Workspace App Shell", **Roles "canvas_user"** (Gen C, without the ACL pair, shows "No roles found").
- Editor: no repair prompt, no console error. Content tree Body > Heading 1, Button 1. Data resources: "Look Up Records 1". Client scripts: "UIBM T23X Count click". Button 1 > Events: "Button clicked" with "Execute - Client script: UIBM T23X Count click" and "REFRESH - Data resource: Look Up Records 1".
- No Save was pressed. Side note: selecting Button 1 and then opening and cancelling the preset picker ("Browse") made Save enabled while Undo stayed disabled; the browser then showed a "Leave site?" dialog on navigation, so the tab was closed without saving. The rows were not changed by this (checked by row diff before the UIBT-00e re-import).
- S, F, N: not run.

## Deviations from the chapter
| Where | Chapter text | What was seen |
|---|---|---|
| 18.2.1 "What these tests did not cover", 18.6 intro, 18.6.3 "Three things stay untested", question 10 | Set C as an update set file is untested; "Sets C to G are not yet imported." | Set C imports with 0 preview problems, runs and opens in UI Builder. |
| 18.6.3 deviation a | The page with the route ACL pair is untested. | The pair imports by update set commit with no elevated role, and UI Builder then shows the role `canvas_user`. Access by a non-admin user is still untested. |
| 18.9 (wrapper) | no type label for two tables | `sys_update_xml.type` used: "UX Client Script" for `sys_ux_client_script`, "UIB Test Values" for `sys_uib_screen_test_values` (the `sys_db_object` labels). |

## sys_ids created (all new; "UIBM Gen C" was only read)
| Table | sys_id |
|---|---|
| `sys_ux_app_config` | `b3cd2b4ad6fbb1865b6c22f0cc3f8540` |
| `sys_ux_page_registry` | `3bf81579fd70098a461e39abda7ef55d` |
| `sys_ux_page_property` | `88176234115ca2b20c5ea1615964914d` |
| `sys_ux_page_property` | `9b3643431a4c9bc50879fb0b75fba925` |
| `sys_ux_screen_type` | `4613a2c1627121cfb7f3ab2a11739a97` |
| `sys_ux_app_route` | `54d1e92fb67c27b9c8044f4a6da68762` |
| `sys_ux_macroponent` | `7c381e4468390c5214ad48a8c5d47c70` |
| `sys_ux_client_script` | `ed9758caccc87c0c5f208255db4dfdfd` |
| `sys_ux_screen` | `6c03cf37a0864bf4eb79d4b9b834b3c3` |
| `sys_uib_screen_test_values` | `00907925ee2fa78c2fb057b43926943e` |
| `sys_security_acl` | `e5be44094fd837b25f5c1eb0124b4982` |
| `sys_security_acl_role` | `ceee30f70093ade475557cc3629837ba` |
| `sys_remote_update_set` | `b6f6f860a859250f6982c76c39fede04` |
| `sys_update_set` | `d175d1c683389310d6401665eeaad302` |

Later, test UIBT-00e re-imported these rows with a changed layout (button above heading). See `../UIBT-00e/result.md`.
