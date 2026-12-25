# T11 path A (second wave on T2/A), second round, result

Two testers, 2026-12-25, Denver time. The earlier tester did the import, the preview, the commit (01:20) and the read-back (01:21), then was stopped before the page and editor checks. It left no notes; its files are `readback.sh` and `readback/`. I (08:43 to 08:50) imported nothing. I read the records that the import left, read the rows again, and did R and B. dev435256, UI Builder 30.1.12 (as given in the request), admin. Global `now-sdk` 4.14.2, every command with `-a pdi`. No `request.md`; the request was the Reset button on the page of T2/A.

**Status: PASS.**

| Letter | Status | Note |
|---|---|---|
| Pre-flight | PASS, proved afterwards | The earlier tester left no output of step 1, so I do not know if it ran the command. The records prove what step 1 asks: the T2/A row has `update_guid` `9f8dd199317e38d7c613b98368bef4d3`, as the answer expects, and the page has `sys_mod_count` 1 (this change only). Step 2 (close the editor tabs): not known. |
| I | PASS | Import, preview and commit by the earlier tester. Retrieved set `19f31a394f91517270d27903beffa141`, "committed": Inserted 1, Updated 1, Deleted 0, Collisions 0, Total 2. Preview: 2 rows, both "commit"; 0 rows in `sys_update_preview_problem`. One local set `e49a153283151f50d6401665eeaad367`, complete, 2 `sys_update_xml` rows; 4 log rows, all Info. |
| Q | PASS | Read again by me: 0 errors, 0 warnings, 0 notes, RESULT clean. The read of 01:21 gives the same, and its 2 rows are equal to mine. |
| R | PASS | `/now/uibm-l2/home`, real clicks: starts at "0"; "+" three times: "3"; Reset: "0"; "−" twice: "-2"; Reset: "0"; "+": "1". Keys: Tab twice and Enter on Reset: "0"; Space three times on "−": "-3"; Tab and Space on Reset: "0". Reset at 0: stays "0". "+" and then a new load: "0". No console error (checked before the reload). |
| B | PASS | Editor URL of the answer, first load: no repair prompt; tree Body > Heading 1, Button 1, Button 2, Button 3, nothing else. Button 3 > Events: "Button clicked" > "Execute - Client script", UIBM L2 Counter Reset. Padding 16px. Save disabled. Not saved. |
| S | not run | |
| N | not run | The impersonation checks are the plan's last step. Read as admin: ACL active, `read`, allow, one role row with `itil`. |

## Nothing else changed
I compared the 12 rows of the T2/A read-back with a new read. 11 are equal. The page row differs only in `composition`, `layout` and `required_translations`; the three old nodes, the three old layout items and the rest of the layout are equal, and only `button_3` is new.
No second copy: in Global one registry row with the path `uibm-l2`, one app config, route, screen type, screen, page, ACL and ACL role row, two page properties, and each of the three counter scripts once.

## Sizes and placement
Window 1456 px: number at x 16, y 68; "+" y 138, 43 x 32; "−" y 186, 43 x 32; Reset x 16, y 234, 74 x 32. So 16 px at the edge and between the buttons, and the old parts stand where they stood in T2.

## Shape checks
`button_3` holds only `label`. The file has 2 rows, not the whole experience.
`check_update_set.py` alone gives 2 errors CP24 (the scripts of "+" and "−" are not in the file). With `--target-rows` (the T2/A `records.json`) and `--previous` (the T2/A file) it gives 0 errors, 0 warnings, 1 note U13 (empty `sys_policy`, the tested form): RESULT clean.

## The answer's untested guesses
"This exact file was not tested": it works.

## Hand fixes
None.

## Prompt problems found
None that blocks. Small: the answer says "the offline checks found no errors", but it does not say that the check needs `--target-rows`. A user who runs the checker on the file alone sees 2 errors.

## Not a fault of the run
At 08:43 other work in the same Chrome was impersonating a user with no roles, and the page gave "Security constraints prevent access to requested page". I did not touch it. It ended at 08:46, and all page checks were done after that, as admin.

## Records on the instance
Page `ddfa3c861dd546d0860d5c1e1d33ee33` changed; new `sys_ux_client_script` `2c66d0cb67da4ce2bf2753a47d50b573`; the retrieved set and the local set named above.
