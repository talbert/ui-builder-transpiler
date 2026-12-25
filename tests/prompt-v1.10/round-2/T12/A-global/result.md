# T12 path A, Global ("UIBM L12 Global"), round 2, result

Status: **PASS** (pre-flight, I, Q, R, B pass; S not run; N not run).
Tester run 2026-12-25, 00:56 to 01:24 Denver. dev435256, admin. Every `now-sdk` command ran with `-a pdi`.

Page URL (for the N step): https://dev435256.service-now.com/now/uibm-l12g/home

| Letter | Status | Note |
|---|---|---|
| Pre-flight | PASS | The 4 reads of step 1 as the answer expects. `itil` = `282bf1fac6112285017366cb5f867469`. Path, ACL and experience name free. No rebuild. |
| I | PASS | Retrieved set `fd5b38e6e3e3a3b0a67c591eb415fc6e`: Preview "Succeeded in 1 Second", Inserted 11, Updated 0, Deleted 0, Collisions 0, 0 rows in `sys_update_preview_problem`. Commit "Succeeded in 0 Seconds" (01:11). Local set `0c5811fe83911f50d6401665eeaad32f` complete, 11 `sys_update_xml` rows, `sys_update_set_log` 13 rows, all Info, 0 Error. |
| Q | PASS | 10 read-back commands, all with `-a pdi`: 0 errors, 0 warnings, 0 notes, RESULT clean. The ACL, its role row, the registry and the screen have `sys_scope` = `global`. ACL active, allow, `admin_overrides` true; one role row, `itil`. |
| R | PASS | `/now/uibm-l12g/home` at 01:17, first load: H1 "Scope test L12" at x 16, y 68; button "Show message" at x 16, y 138, 136 x 32, primary. Real clicks show the banner. The banner is one info `now-alert` "Hello", icon `circle-info-outline`, light blue, top centre (x 337, y 68, 396 x 58, window 1070 wide). A second press while it shows: still one banner. A real click on its X removes it (0 left). A real Return key on the button shows it too. No console error. |
| B | PASS | The answer's editor URL opened at the first load (20 s). No repair prompt, no error badge. Tree: Body > Heading 1, Button 1; one client script. No scope banner. Body padding 16px. Save disabled, not pressed. Editor console and Events tab not opened. |
| S | not run | |
| N | not run | Access of a user with and without `itil`: the last step. |

## Hand fixes
None. I filled in the two paths (`cd` and `T`), as the answer tells the user to do.

## Method note
For the key test I set the focus on the button with a script in the page and then pressed a real Return key. Before that I tried Shift+Tab from an empty part of the page; it moved the focus to the user menu of the platform and Return opened that menu. I pressed Escape and Tab, chose nothing in the menu, and loaded the page again.

## Prompt problems found
None. The missing edge space of round 1 is gone.

Not checked: a phone width (the Chrome window is shared with other testers, 1070 x 798).

## Left on the instance
The 11 rows of `records.json` (ids as written), the retrieved set and the local set above. No incident touched.

## Files added
`readback/`, `readback.sh`, `result.md`.
