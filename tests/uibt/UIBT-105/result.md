# UIBT-105: update set XML wrapper, the parts that B1-04 left out

**Status: PARTIAL.** Five of six files gave a full answer (load, preview, commit, stored rows). The Share file was loaded and previewed, but not committed (see "File s"). Letters I, Q, R ran. B, S, F not run. dev435256, 2026-11-28 about 15:05 to 15:15 Denver.

## Method
`gen_t105.py` and `gen_t105_e2.py`. Each file holds the 12 rows of test UIBT-23-XML (set C plus the route ACL pair) under new sys_ids and a new path, with **one** change. Import as in UIBT-23-XML: upload as a retrieved update set, **Preview Update Set**, **Commit Update Set**. `ids.json` has every sys_id; `rows-after-commit.json` has the stored rows.

| File | Path | The one change |
|---|---|---|
| `out/uibm-t105a.xml` | `uibm-t105a` | every reference field of the 12 payloads has a wrong `display_value` ("UIBM WRONG display value"; on the ACL rows "UIBM wrong op / type / acl / role"). `sys_scope` and `sys_package` keep "Global". 18 wrong values in all |
| `out/uibm-t105b.xml` | `uibm-t105b` | every `sys_update_xml.type` is "UIBM Wrong Label" |
| `out/uibm-t105c.xml` | `uibm-t105c` | the fields of every payload stand in reverse alphabetical order (`sys_updated_on` first) |
| `out/uibm-t105d.xml` | `uibm-t105d` | payload `sys_update_name` = `uibm_t105d_<table>_<sys_id>`; `sys_update_xml.name` = `<table>_<sys_id>` |
| `out/uibm-t105e.xml` | `uibm-t105e` | no `sys_update_name` in the payloads; `sys_update_xml.name` = `uibm_t105e_<table>_<sys_id>` |
| `out/uibm-t105e2.xml` | none (one `sys_ux_screen_type` row "UIBM T105E2 Home") | as e, but one row with no reference field |
| s: `sources/share/files/3451236-next-experience-drawer-component/sys_remote_update_set_e43ea3a086fe4062b3b72101ed6d2589.xml` | none | the Share Drawer file, the smallest envelope of section 16.4.7, as it is |

## Results
| File | Retrieved set | Preview | Commit | Page |
|---|---|---|---|---|
| a | `19debdd1b08d33035f02c043bfb7d022` | previewed, 0 problems, 12 `commit` / `insert` | committed | renders; "Clicks: 1" after one click |
| b | `f12147894937115fd8032a8f0b9bf791` | previewed, 0 problems, 12 `insert` | committed | renders; "Clicks: 1" |
| c | `7f2ea792da47401ddb580caf193af3bd` | previewed, 0 problems, 12 `insert` | committed | renders; "Clicks: 1" |
| d | `f8c071f21144869f1032c58ef3291a5b` | previewed, 0 problems, 12 `insert` | committed | renders; "Clicks: 1" |
| e | `5530a36a9cb2e284a9b99519d55c1d1b` | previewed, **10 errors**; all 12 rows still `commit` / `insert` | no Commit button; not committed | no rows |
| e2 | `972fdbe97c206eeba6b0c7f97220087a` | previewed, 0 problems, 1 `insert` | committed | (no page) |
| s | `e43ea3a086fe4062b3b72101ed6d2589` | previewed, **3 errors**; 17 rows `commit` / `insert`, 3 rows `commit` / `table_not_found` | not committed (my choice) | |

## Stored rows
- **a.** All 12 rows exist. Every reference field holds the sys_id of the payload (for example `sys_ux_screen.app_config`, `.macroponent`, `.screen_type`; `sys_security_acl.type` = `b9eb8a1b873303002941b53046cb1234`, `.operation` = `read`; `sys_security_acl_role.sys_user_role` = `8536f54bc713330072b211d4d8c26080`). The wrong display values are not used for anything.
- **b.** All 12 rows exist. The local `sys_update_xml` rows of the commit keep the wrong text: `type` = "UIBM Wrong Label" on all 12. Nothing checks or repairs the label.
- **c.** All 12 rows exist and equal the payload.
- **d.** All 12 rows exist. **Each record holds the `sys_update_name` of the payload** (`uibm_t105d_sys_ux_screen_…`), not `sys_update_xml.name`. The local `sys_update_xml.name` stays `<table>_<sys_id>`. So the record and its update row now disagree. Not tested: what a later change of such a record writes.
- **e.** The 10 errors are all of one kind: "Could not find a record in `<table>` for column `<column>` referenced in this update" (`sys_ux_macroponent` / `macroponent` 2, `sys_ux_app_config` / `app_config` 2, `sys_ux_page_registry` / `page` 2, `sys_ux_screen_type` / `screen_type` 2, `sys_ux_screen` / `screen` 1, `sys_security_acl` / `sys_security_acl` 1; list in `e-preview-problems.json`). The rows that these columns point to are in the same file. The same file with normal names has no problem (test B1-04, "No `sys_update_name` in the payloads"). So **the preview finds a referenced row of the same set by `sys_update_xml.name` = `<table>_<sys_id>`**. The form then has no "Commit Update Set" button. I did not accept the problems.
- **e2.** The committed row has `sys_update_name` = `sys_ux_screen_type_68aa9b17c89297c0d34e6c07086f27f7`. The local and the retrieved `sys_update_xml` rows have `name` = `uibm_t105e2_sys_ux_screen_type_68aa…`. So with no `sys_update_name` in the payload **the platform computes `<table>_<sys_id>`; it does not copy `sys_update_xml.name`**.
- **s.** The file loaded with no message: retrieved set "uib-drawer_2025-11-04 23:50:55", state `loaded`, 20 rows, application `8189b82dc39472102d6db90ed4013137` (`x_363288_uib_drawr`), `sys_created_by` `CLI`. After the load the platform had set `sys_recorded_at`, `update_domain` = `global`, `replace_on_upgrade` = `false` and `sys_mod_count` = `0`; `action`, `payload_hash` and `update_guid` were empty; the `db_image` row has an empty `type`. Preview: "Preview problems for uib-drawer_2025-11-04 23:50:55: 3 Errors | 0 Warnings. To commit this update set you must address all problems." The three errors are "Could not find a table sys_ux_lib_component_slot this update requires" (the three Component Slot rows). No problem names the envelope, the missing application or the missing fields.

## File s: why it was not committed
The commit would create a scoped application (`sys_app` "uib-drawer", scope `x_363288_uib_drawr`) and 16 more rows from a third-party file, none with the "UIBM" prefix. The brief forbids installing apps and asks for the prefix on every new record. The open point (does the smallest real envelope load?) is answered by the load and the preview. The retrieved set is left in state `previewed` with 3 open errors; it can be deleted, or committed after a decision by the owner.

## Open points settled
Line numbers in the column "Place" are the ones of `tests/uibt/UNSURE-BACKLOG.md` (made 2026-11-28). The chapters were edited after that, so find the place by its section name.

| Place | Statement in the monograph | What the test showed | Settled |
|---|---|---|---|
| ch16 16.4.6 (line 811); ch18 18.9.3 (line 2163) | "It is not known whether a wrong `type` text causes harm." / "We did not test whether a commit fails when `sys_update_xml.type` holds another label." | No harm. Preview clean, commit succeeds, the page runs. The wrong text stays in the local `sys_update_xml` rows, where a person reads it in lists. | yes |
| ch16 16.21 question 20 (line 3155) | "Does a commit fail when `sys_update_xml.type` holds an old table label? Not tested." | It does not fail. | yes |
| ch16 16.4.9 "Not tested" (line 885); ch18 18.9.4 (line 2193); ch18 18.12 question 6 (line 2375) | "Not tested. A wrong `display_value`. A wrong `sys_update_xml.type`." / "So a wrong `display_value` is likely harmless." / "Does a wrong `display_value` or a wrong `sys_update_xml.type` cause a preview problem?" | Neither causes a preview problem or a commit problem. The reference is the sys_id text; the `display_value` attribute is ignored on the 18 references tested, the ACL `type`, `operation` and role included. | yes |
| ch16 16.21 question 22 (line 3157) | "Does a preview or commit accept payload fields that are not in alphabetical order? Not tested." | Yes. Reverse order previews clean and commits. | yes |
| ch16 16.4.9 (line 874); ch18 18.9.4 (line 2189) | "Whether the platform computed it or copied `sys_update_xml.name` is not known." | Computed (file e2). And when the payload has its own `sys_update_name`, the record keeps that text even if it differs from `sys_update_xml.name` (file d). | yes |
| ch16 16.4.7 (line 829) | "We did not load that Share file." | It loads as it is, and the platform fills the same four wrapper fields as for our own small file. The preview stops on 3 errors about a table that this instance does not have (`sys_ux_lib_component_slot`), not about the envelope. Not committed. | partly (load and preview yes; commit not run) |

## Deviations and new facts for the monograph
| Where | Chapter text | What was seen |
|---|---|---|
| ch18 18.9.3 / ch16 16.4 | `sys_update_xml.name` "equals `sys_update_name`" (a description) | It is also a need for the preview: with another text in `sys_update_xml.name` the preview cannot find referenced rows of the same set and reports "Could not find a record in … referenced in this update" for each reference. A file of rows with no references still previews clean. |
| ch18 18.9.4 | the payload element `sys_update_name` is optional | True. If it is written it must equal `<table>_<sys_id>`; the commit stores whatever the payload says. |
| ch16 16.4.7 / ch07 | the Drawer file | On dev435256 (UI Builder 30.1.12) the table `sys_ux_lib_component_slot` does not exist, so a component file from November 2025 with slot rows does not preview clean. |

## Records created
- Experiences a, b, c, d: 12 rows each (10 experience rows and the ACL pair), ids in `ids.json`. Registries: a `e41663fcc796f9668f86db2f05cf1831`, b `335c2fa7ccdd0429d441115508b339fd`, c `1d8b0d94c410aa78ae3d7a353ab78aae`, d `165be5f8b9572f185ea6dc75b61378d7`.
- `sys_ux_screen_type` `68aa9b17c89297c0d34e6c07086f27f7` "UIBM T105E2 Home".
- Retrieved update sets: the seven of the table above. e (`5530a36a…`) is `previewed` with 10 open errors and no committed rows.
- **Without the "UIBM" prefix:** `sys_remote_update_set` `e43ea3a086fe4062b3b72101ed6d2589` "uib-drawer_2025-11-04 23:50:55" with its 20 `sys_update_xml` rows, 20 `sys_update_preview_xml` rows and 3 `sys_update_preview_problem` rows. No record of the Drawer component itself was created.

## Added 2026-11-28, about 16:50 Denver time: file s committed (batch "P-share")

**Status of UIBT-105 is now PASS.** The part left open was the commit of the Share Drawer file. The owner allowed commits of Share files on dev435256 on 2026-11-28 (BRIEF.md, last section), so the reason in "File s: why it was not committed" no longer applies.

What was done:
1. The retrieved set `e43ea3a086fe4062b3b72101ed6d2589` of the first run was gone (form: "Record not found"; Table API and now-sdk: 0 rows). I do not know who removed it. I uploaded the same file again, unchanged. The new retrieved set has the same sys_id, because the file carries it.
2. **Preview Update Set**: state `previewed`, the same 3 errors ("Could not find a table sys_ux_lib_component_slot this update requires"), 17 rows `commit` / `insert`, 3 rows `skip` / `table_not_found`.
3. List "Update Set Preview Problems": the column "Available Actions" offers only **Skip remote update** for this kind of error. I clicked it on each of the 3 rows; `status` became `skipped`.
4. The form then showed **Commit Update Set** (before the skip it had no such button). Commit: "Update set committed - Succeeded in 2 Seconds". State `committed`; Inserted 17, Collisions 3, Total 20.
5. Local update set `047ca51283bc1710d6401665eeaad337` ("uib-drawer_2025-11-04 23:50:55", complete, application `8189b82dc39472102d6db90ed4013137`), 17 `sys_update_xml` rows.

What it created: the scoped application `sys_app` "uib-drawer" (`x_363288_uib_drawr`, `8189b82dc39472102d6db90ed4013137`) and 18 more records (component, macroponent, toolbox row, 2 assets and their link, 7 attributes, 2 events, 1 image with its attachment). The 3 `sys_ux_lib_component_slot` rows were not created. All sys_ids: `../SHARE-IMPORT/result.md`, "File 1".

What the smallest envelope does on a commit:
- The payloads have no `sys_created_on` and no `sys_updated_on`. The commit wrote the commit time in both.
- `sys_ux_lib_component_attr.order` is the text `NaN` in the file. It is stored empty.
- A missing or empty `sys_name` is computed.
- The local `sys_update_xml` rows keep the empty `action` of the file.

What works afterwards (test page "UIBM TSHARE", `/now/uibm-tshare/home`): the Drawer renders, closes on a backdrop click and shows its three slots at runtime and in UI Builder. The skipped slot rows are not missed, because the slot names are also in `sys_ux_macroponent.root_component_definition.availableSlots`.

| Place | Statement in the monograph | What the test showed | Settled |
|---|---|---|---|
| ch16 16.4.7 | "We did not load that Share file." | It loads, previews with 3 errors about a table this instance lacks, and commits after "Skip remote update" on those rows. The component then works. | yes |
