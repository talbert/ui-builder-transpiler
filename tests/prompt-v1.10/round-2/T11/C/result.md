# T11 path C (second wave on T2/C), second round, result

Two testers, 2026-12-25, Denver time. This run was not "not started": the earlier tester had done steps 1 to 6 and the read-back (01:18 to 01:20) in the user's own project `T2/C/project`, and was stopped before the page and editor checks. It left no notes; its logs stand in that project (`before.sh`, `before/`, `build.log`, `install.log`, `readback.sh`, `readback/`). I (08:43 to 08:50) built and installed nothing. I checked its files, read the rows again, and did R and B. dev435256, UI Builder 30.1.12 (as given in the request), admin. now-sdk 4.14.3 (project) for the install; my reads used the global 4.14.2, always `-a pdi`.

**Status: PASS.**

| Letter | Status | Note |
|---|---|---|
| Pre-flight | PASS, partly proved afterwards | Step 1: scope `x_906694_uibm_l2`, `keys.ts` is there, and `scopeId` `bb9426e64d0d783520344a9da7ccfec8` is the `sys_id` of the one `sys_app` row. Step 2: the read in `before/` is from before the install. The old `records.json` is overwritten (by step 4), so I made it again from the new one without the Reset parts: 0 errors, 0 warnings, 1 note V02 (role row; the answer named it). Step 3 (`diff` with the old files): no output was kept and the old files are gone, so I cannot check it again. |
| I | PASS | By the earlier tester. The two files in the project are equal to those of `T11/C/project`. `build.log`: no ERROR; the install deletes nothing; 15 files, as the answer says; `check_page.py` clean (run again by me). `install.log`: "Installation completed" (01:19), rollback context `4c3a997e83d11f50d6401665eeaad3f0`. syslog "Duplicate entry" for this app, last 24 hours: none. `sys_metadata`: 15 rows (14 before); the only new one is the Reset script. |
| Q | PASS | Read again by me: 0 errors, 0 warnings, 1 note V02 (role row `c5eb1bf89fa740a88a150e918a605541`, bound to `itil`). RESULT clean. The 13 rows read at 01:20 are equal to mine. |
| R | PASS | `/x/906694/uibm-l2/home`, real clicks: starts at "0"; "+" three times: "3"; Reset: "0"; "−" twice: "-2"; Reset: "0"; "+": "1". Keys: Tab twice and Enter on Reset: "0"; Space three times on "−": "-3"; Tab and Space on Reset: "0". Reset at 0: stays "0". "+" and then a new load: "0". No console error (checked before the reload). I cannot say how the first load after the install looked. |
| B | PASS | Editor URL of the answer, first load: no repair prompt; tree Body > Heading 1, Button 1, Button 2, Button 3, nothing else. Button 3 > Events: "Button clicked" > "Execute - Client script", UIBM L2 Counter Reset. Banner "Different application scope. The page is in UIBM L2 Fluent." and Save disabled (the answer named both). Not saved. |
| S | not run | |
| N | not run | The impersonation checks are the plan's last step. Read as admin: ACL active, `read`, allow, one role row with `itil`. |

## Nothing else changed
`before/` (12 rows) against a new read (13 rows): 11 rows are equal, the Reset script is new, and the page row differs only in `composition`, `layout` and `required_translations`. The three old nodes, the three old layout items and the rest of the layout are equal; only `button_3` is new.
No second app: one `sys_app` row has the scope `x_906694_uibm_l2`. No second copy: one registry row in the app, one ACL role row (the same `sys_id` as in T2), and each of the three counter scripts once.

## Sizes and placement
Same as T11/A: "+" and "−" 43 x 32 px, Reset 74 x 32 px at x 16, y 234; 16 px at the edge and between the buttons.

## Shape checks
`button_3` holds only `label`. The install changed the page row but left its `sys_mod_count` (0) and `sys_updated_on` (01:03) as they were, so these two fields do not show that a Fluent install changed a row.

## The answer's untested guesses
"This exact version was not installed": it works. 15 files and 15 rows: true.

## Hand fixes
None seen: the source, `records.json` and `scopeId` are as the answer says.

## Prompt problems found
None that blocks. Small: step 4 copies the new files over the old ones with no copy kept, so after it nobody can repeat steps 2 and 3. One line that keeps the old two files would help.

## Not a fault of the run
See T11/A: another user was impersonated in the same Chrome until 08:46. The page checks were done after that, as admin.

## Records on the instance
App `bb9426e64d0d783520344a9da7ccfec8`: page `de54e2fe9b6f4dc885d0a657d997d04a` changed, new client script `c022aca5258a436e8949fa7997325564`; 15 rows. The T2/C source is now the T11 source; `T11/C/project` is as delivered. There is no `node_modules` in either folder.
