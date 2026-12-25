# T12 path A, named global app ("UIBM L12 Named"), round 2, result

Status: **PASS** (pre-flight, I, Q, R, B pass; S not run; N not run).
Tester run 2026-12-25, 00:56 to 01:24 Denver. dev435256, admin. Every `now-sdk` command ran with `-a pdi`.

Page URL (for the N step): https://dev435256.service-now.com/now/uibm-l12b/home

| Letter | Status | Note |
|---|---|---|
| Pre-flight | PASS | App row: "UIBM Scope Test B GlobalApp", scope `global`, version 0.0.1, source `global`: the two guesses of the answer are right. `itil` = `282bf1fac6112285017366cb5f867469`. Path, ACL and experience name free. No rebuild. |
| I | PASS | Retrieved set `3f7af25b5f44f690fb73407afd90ada2`: Preview "Succeeded in 1 Second", Inserted 11, Updated 0, Deleted 0, Collisions 0, 0 rows in `sys_update_preview_problem`. Commit "Succeeded in 1 Second" (01:12). Local set `bdb8d5b283d11f50d6401665eeaad369` complete, 11 `sys_update_xml` rows, `sys_update_set_log` 13 rows, all Info, 0 Error. |
| Q | PASS | 10 read-back commands, all with `-a pdi`: 0 errors, 0 warnings, 0 notes, RESULT clean. The ACL, its role row, the registry and the screen have `sys_scope` = `e50fc91ae89342c9bb1e4b6cf36f6751`. ACL active, allow, `admin_overrides` true; one role row, `itil`. |
| R | PASS | `/now/uibm-l12b/home` at 01:19, first load: H1 "Scope test L12" at x 16, y 68; button "Show message" at x 16, y 138, 136 x 32, primary. Real clicks show the banner. The banner is one info `now-alert` "Hello", icon `circle-info-outline`, light blue, top centre (x 337, y 68, 396 x 58, window 1070 wide). A second press while it shows: still one banner. A real click on its X removes it (0 left). A real Return key on the button shows it too. No console error. |
| B | PASS | The answer's editor URL opened at the first load (20 s). No repair prompt, no error badge. Tree: Body > Heading 1, Button 1; one client script. Banner "Different application scope. The page is in UIBM Scope Test B GlobalApp.", as the answer says. Body padding 16px. Save disabled, not pressed. Editor console and Events tab not opened. |
| S | not run | |
| N | not run | Access of a user with and without `itil`: the last step. |

## Hand fixes
None. I filled in the two paths (`cd` and `T`), as the answer tells the user to do.

## Method note
For the key test I set the focus on the button with a script in the page and then pressed a real Return key.

## Prompt problems found
None. The missing edge space of round 1 is gone.

Not checked: a phone width (the Chrome window is shared with other testers, 1070 x 798).

## Left on the instance
The 11 rows of `records.json` (ids as written), the retrieved set and the local set above. No incident touched.

## Files added
`readback/`, `readback.sh`, `result.md`.
