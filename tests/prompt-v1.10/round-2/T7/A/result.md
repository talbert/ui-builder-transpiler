# T7 path A (update set XML), round 2, result

**Status: PASS** (pre-flight, I, Q, R, B pass; S not run; N not run; one side check of R, the Workspaces menu, not confirmed on screen)

Tester run 2026-12-25, 00:56 to 01:23 Denver time. dev435256, UI Builder 30.1.12, always with `-a pdi`.

| Letter | Status | Note |
|---|---|---|
| Pre-flight | PASS | All 8 reads of step 1: UI Builder 30.1.12; path `uibm-l7`, ACL `now.uibm-l7.*`, app config, list menu, category, audience: empty (read before the T7/C install). `itil` = `282bf1fac6112285017366cb5f867469`, so no `sed` and no new file. Log: `tester/preflight.log`. |
| I | PASS | The file of the answer as it is (30 rows). Upload about 01:02; Preview "Succeeded in 4 Seconds", Inserted 30, Updated 0, Deleted 0, Collisions 0, Total 30, 0 rows in `sys_update_preview_problem`; Commit "Succeeded in 2 Seconds" (01:06). |
| Q | PASS | Local set `1247113a83911f50d6401665eeaad32f` (complete), 30 `sys_update_xml` rows, no Error in the log. `verify_readback.py records.spliced.json readback --alias pdi --global`: 0 errors, 0 warnings, 0 notes, RESULT clean. Log: `tester/q.log`. |
| R | PASS | `/now/uibm-l7/home`: "You don't have any dashboards yet". List page by a real click on the icon: opened on "My Lists" (a list the admin owns), as the answer warns; click on "Lists" > "UIBM L7 Incidents" > "UIBM L7 Active incidents": 271 rows, the same as a read of `active=true` (39 more are not active); columns Number, Short description, Priority, State. A real click on the number INC0010849 opened `/now/uibm-l7/record/incident/c4279db683911f50d6401665eeaad31b` in a tab, with the full form and Save. No "+" in the tab bar. Console: no error on home, list and record. Workspaces menu: see below. |
| B | PASS | The answer's address opened "UIBM L7 Record Default" within 30 s, scope Global, overlays, body and data resources in the tree, no repair prompt, 2 warnings. Not saved. |
| S | not run | |
| N | not run | The access check of the answer needs impersonation. |

A click on another cell of the row (Short description) only selects the cell; the record opens by the number link. This is how the stock workspace list works.

## The Workspaces menu: not seen on screen, and why
The answer says: "The workspace shows in the Workspaces menu after a reload; if not, sign in again." I loaded the L7 and L8 workspaces many times and opened the menu three times (last time 01:18). The new workspaces were not in it; neither was any UIBM workspace newer than UIBM Z1F of 2026-11-28 22:49 (P7 to K7 are missing too). Cause: this browser, not the answer.
- The server gives the right menu: a read of `/api/now/ui/polaris/menu` has "Workspaces > UIBM L7 Workspace" and "Workspaces > UIBM L8 Workspace", each for `/now/...` and `/x/906694/...`.
- The browser's `localStorage` for the instance is full: 5,242,740 characters in 1,211 keys; 41 `sn.polaris...headerMenuItems...` keys hold about 4.05 million of them. The platform cannot store the new menu and shows an old copy. The console says it for another key: `QuotaExceededError ... exceeded the quota`.
- "Sign in again", the answer's next step, is not run (testers must not sign out). I did not clear the storage, because other testers use the same browser.

## Hand fixes
None.

## Prompt problems found
1. Small: the check says "Click a row". Only the link in the Number column opens the record. The text should say "click the number", and the notes should tell the user, who asked for "a click on a row", about it.
2. Small: the menu check does not name the full browser storage as a reason.

The problems of round 1 (no word about "Lists"; the generator's own folders in `cd` and `T=`) are fixed.

## Records left
The 30 rows; retrieved set `d71f44be7eaf8acc9b8c75deea3bc717`, local set `1247113a83911f50d6401665eeaad32f`. Registry `67bdfaec906e37855d94d20c2eaf633c`, page `503a64e20d3c6e59b31e8162757162d6`, ACL `3e2cfd323e183378a06d84df63eb5520`. Test incident INC0010849 "UIBM L7 list check" (made by Table API, not changed later). The session's application and update set were not changed.
