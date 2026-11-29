# UIBT-00e

**Status: PASS** (settles question 9). Feature: a second import of a changed page under the same sys_ids. Base: the rows of UIBT-23-XML (set A + set C, 12 rows), not a bare set B. dev435256, 2026-11-27 about 20:35 to 20:40 Denver.

## What was done
1. First import: `../UIBT-23-XML/out/uibm-t23x.xml` (committed, see that test).
2. `out/uibm-t00e-1-layout2.xml`: `python3 ../UIBT-23-XML/gen_t23x.py --reuse ../UIBT-23-XML/out/uibm-t23x.manifest.json --variant layout2 --setname "UIBM T00e re-import changed layout" --outname uibm-t00e-1-layout2 --outdir out`. Same 12 record sys_ids. One change: `sys_ux_macroponent.layout.default.items` reversed (button first). New retrieved-set id, new `update_guid` per row, `update_guid_history` = only the new guid, newer `sys_updated_on` and `sys_recorded_at`.
3. `out/uibm-t00e-3-layout2-history.xml`: `python3 add_history.py ../UIBT-23-XML/out/uibm-t23x.xml out/uibm-t00e-1-layout2.xml out/uibm-t00e-3-layout2-history.xml "UIBM T00e re-import with guid history"`. The same payloads as file 2, but each row's `update_guid_history` is `<new guid>:<new hash>,<guid of the first import>:<hash of the first import>`.
4. Table API side check on the page of UIBT-04.

## Results
| Step | Preview | Commit |
|---|---|---|
| File 2 (no history), retrieved set `8c6b026e42923d9698cc0c48e1129e97` | "Preview problems ...: 1 Errors \| 0 Warnings. To commit this update set you must address all problems." 11 rows `update`; the changed page row `collision_update` with the error **"Found a local update that is newer than this one"**. | Not committed. Left in state `previewed` with the problem open. |
| File 3 (history names the first import), retrieved set `b737d27ad400fb2d001fbcfe2ce05a73` | "Succeeded", 0 problems, all 12 rows `commit` / `update`. | "Update set committed". |

- The collision is not about dates: the remote row of file 2 had `sys_updated_on` 03:34:25 UTC and a later `sys_recorded_at`; the local `sys_update_xml` row was from 03:31:46 UTC. The local row had `update_guid` `8d8f348c798cba2465eb993bf9cffd46`. File 2's history did not hold that guid; file 3's did. That was the only difference between file 2 and file 3 for this row.
- The 11 rows whose content did not change gave no problem in file 2, although their `update_guid`, `payload_hash` (my Java hash includes the date fields) and dates differed.
- Q after the commit of file 3 (`rows-t23x-after-reimport.json`, `reimport-diff.txt`): `sys_ux_macroponent.layout` has the reversed items; no other content field changed. `sys_created_on` of all 10 rows now holds the stamp of the new payload (the commit overwrites it).
- R after the commit: `/now/uibm-t23x/home` shows the button "Count" above "Clicks: 0" (button top 52 px, heading top 84 px); a click gives "Clicks: 1".
- Table API: `POST /api/now/table/sys_ux_macroponent` with a `sys_id` that exists -> **403** "Operation Failed / Error during insert of sys_ux_macroponent (UIBM T00e duplicate id)"; the row is unchanged. `PATCH` on the same row with a changed layout -> 200 (`rows-t04-after-patch.json`; `flex-direction` is now `row`, `sys_mod_count` 2).

## Letters
I: ran (two files). Q: ran. R: ran (extra). B, S, F: not run.

## Deviations from the chapter / new rules
| Where | Chapter text | What was seen |
|---|---|---|
| 18.12 question 9, 18.2.1 "A second import of a changed row under the same sys_id" | Open. | It collides in preview when the row's content changed and the file's `update_guid_history` does not name the `update_guid` of the local version. It previews clean and commits when the history names it. Unchanged rows never collide. |
| 18.9 / question 5 | `update_guid` is "not needed". | True for a first import. For a re-import the generator must keep the `update_guid` of each row it wrote and write `update_guid_history` as `new:hash,old:hash` (newest first worked). Otherwise a person must accept the remote update for every changed row. |

## Records
- `sys_remote_update_set` `8c6b026e42923d9698cc0c48e1129e97` "UIBM T00e re-import changed layout" (previewed, 1 open problem, not committed).
- `sys_remote_update_set` `b737d27ad400fb2d001fbcfe2ce05a73` "UIBM T00e re-import with guid history" (committed) and its local update set.
- Changed rows: the 12 rows of UIBT-23-XML (same sys_ids, see that test) and `sys_ux_macroponent` `1fa880d0197be9e806d7480830c460ac` (UIBM T04 Home default, layout patched).
- Not tested: "Accept remote update" on the problem of file 2; the order of entries inside `update_guid_history`; a re-import after a UI Builder save of the page.
