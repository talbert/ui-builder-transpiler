# UIBT-113: second import of changed rows

**Status: PASS.** Letters I, Q, R (case 1), S used as a step in case 3. F not run.
dev435256, UI Builder 30.1.12, 2026-11-28 about 15:44 to 15:48 Denver (22:44 to 22:48 UTC), batch K-backlog2, user `admin`.

## Base and tool
Base: the page of UIBT-23-XML, `sys_ux_macroponent` `7c381e4468390c5214ad48a8c5d47c70` ("UIBM T23X Home default"), as UIBT-00e left it. Before this test the local `sys_update_xml` row had `update_guid` `cc21173d33f5f2d3f7c4c08a268a8191` and `update_guid_history` `cc21173d…:-1643379719,8d8f348c…:1099069993`.

`reimport.py <label> <history> "<set name>"` takes the last committed file of UIBT-00e, keeps ONLY the page row, changes the heading text to "Clicks <label>: ", gives the row a new `update_guid` and a new `payload_hash` (Java `String.hashCode`), and writes the given text into `update_guid_history` (`NEW` = the new `guid:hash` pair). Files: `out/uibm-t113-K1.xml` to `K4.xml`.

## Results
| Case | File and `update_guid_history` | Preview | Commit | Final row |
|---|---|---|---|---|
| 1 | K1: only the new pair | 1 error, "Found a local update that is newer than this one"; preview row `collision_update` | I opened the problem record and clicked **"Accept remote update"**. The problem got `status` = `ignored`. "Commit Update Set" then worked: `committed`. | Heading "Clicks K1: 0" at `/now/uibm-t23x/home`. Local `sys_update_xml`: `update_guid` = the K1 guid; `update_guid_history` = `K1,cc21173d…,8d8f348c…`. The platform put the old local history behind the file's history by itself. |
| 2 | K2: `<K1 pair>,NEW` (OLD pair first, new pair last) | 0 problems | `committed` | Heading text "Clicks K2: ". Local history = `K1,K2,K1,cc21173d…,8d8f348c…` (the file's text, then the old local text; the double entry is kept). |
| 3a | A Save in UI Builder first (no edit: select Button 1, cancel the preset picker, Save). The local row then had the new `update_guid` `c6dd1996c7b817108471d0323f49d9bb` in the update set "Default". Then K3: `NEW,<K2 pair>` (the last IMPORTED version) | 1 error, same text, `collision_update` | Not committed. Left `previewed` with the open problem. | unchanged |
| 3b | K4: `NEW,<c6dd1996… pair>` (the version that UI Builder wrote; read from the local `sys_update_xml` row) | 0 problems | `committed` | Heading text "Clicks K4: ". The commit replaced the whole row: the nine default properties and the key `preset` that the Save had added to `button_1` are gone, `bundles` is empty again, `sys_mod_count` is `0`, `sys_created_on` = the payload value. |

Retrieved sets: K1 `5b3b06ca352ba6a637a053cc838c2091`, K2 `1a3f5815396b51539a09c022ffc21cd4`, K3 `359544f4fd1dfa4d27f00e2c8f582054` (previewed, 1 open problem, not committed), K4 `70ac5a0bc31304971d3cca54f266607c`.

## Rules that follow
- The preview only asks: does the file's `update_guid_history` hold the `update_guid` of the CURRENT local version of the row? Where it stands in the list does not matter (case 2). The pair of an older version does not help (case 3a).
- "Accept remote update" is a full way around a missing history. It sets the problem to `ignored`; the commit then writes the remote row.
- Every local change after the last import makes a new local `update_guid`. A UI Builder Save does this even with no edit. So a transpiler that re-imports must read the current `update_guid` and `payload_hash` from the instance (`sys_update_xml`, `name` = `<table>_<sys_id>`, newest row with an `update_set`) and put that pair into the history. Keeping its own last pair is not enough once a person has saved the page.
- A commit of a re-import overwrites hand edits without a warning when the history names them.

## Open points settled
| Place | Statement in the monograph | What the test showed | Settled |
|---|---|---|---|
| ch16 16.4.10 ("Not tested: the button 'Accept remote update' on the problem of file 2. The order of the pairs inside `update_guid_history`. A second import after a UI Builder Save of the page.") U-0704 | as quoted | All three tested (cases 1, 2, 3). | yes |
| ch16 16.21, results paragraph ("Tests UIBT-23-XML and UIBT-00e ran later on the same day ... They add the rules of section 16.4.10. A second …") U-0783 | as quoted | Rules extended as above. | yes |
| ch18 18.9.7 ("So a transpiler must keep the `update_guid` and the `payload_hash` of each row that it wrote ... Without the history, a person must accept the remote update for every changed row. The step 'Accept remote update' was not tested.") U-1110 | as quoted | "Accept remote update" works. The rule "keep the `update_guid`" is not enough after a hand edit: the pair of the current local version is needed. The hash in the pair was the true one in all cases; a wrong hash was not tested. | yes |
| ch18 18.9.7 ("The order of the entries was not varied.") U-1111 | as quoted | Varied: old pair first works. | yes |

## Records changed
Rows of UIBT-23-XML only: `sys_ux_macroponent` `7c381e4468390c5214ad48a8c5d47c70` (now "Clicks K4: ", button above heading), and through the Save also `sys_ux_screen` `6c03cf37a0864bf4eb79d4b9b834b3c3` (`event_mappings` likely `[]`; not read back). Four retrieved sets and three local update sets named "UIBM T113 ...". One `sys_update_xml` row in the update set "Default" (the UI Builder Save).
