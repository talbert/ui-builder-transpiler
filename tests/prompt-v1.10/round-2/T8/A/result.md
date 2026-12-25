# T8 path A (update set XML), round 2, result

**Status: PASS (with N)** (pre-flight, I, Q, R, B, N pass; S not run; access by role not run; one side check of R, the Workspaces menu, not confirmed on screen)

Tester run 2026-12-25, 00:58 to 01:23 Denver time. dev435256, UI Builder 30.1.12, always with `-a pdi`.

| Letter | Status | Note |
|---|---|---|
| Pre-flight | PASS | All 8 reads of step 1: UI Builder 30.1.12; path `uibm-l8`, ACL `now.uibm-l8.*`, app config, list menu, action config, `action_name` `uibm_l8_ping`: empty (read before the T8/C install). `itil` = `282bf1fac6112285017366cb5f867469`, so no `sed` and no new file. Log: `tester/preflight.log`. |
| I | PASS | The file of the answer as it is (34 rows). Upload about 01:02; Preview "Succeeded in 1 Second", Inserted 34, Updated 0, Deleted 0, Collisions 0, Total 34, 0 rows in `sys_update_preview_problem`; Commit "Succeeded in 2 Seconds" (01:09). |
| Q | PASS | Local set `a5e7993e83911f50d6401665eeaad3be` (complete), 34 `sys_update_xml` rows, no Error in the log. `verify_readback.py records.spliced.json readback --alias pdi --global`: 0 errors, 0 warnings, 0 notes, RESULT clean. `sys_declarative_action_assignment.specificity` = 21, `experience_restricted` = true. Log: `tester/q.log`. |
| R | PASS | `/now/uibm-l8/home` opens. `/now/uibm-l8/simplelist/incident` (title "undefined", as the answer says): a real click on the number INC0010846 "UIBM L8 test" opened `/now/uibm-l8/record/incident/eb171db683911f50d6401665eeaad31d` with "Save" and "UIBM L8 Ping" side by side at the top right. A real click on Ping: blue info message "Ping". List page > "Lists": "No lists available", as the answer says. No "+" in the tab bar. Workspaces menu: see below. |
| B | PASS | The answer's address opened "UIBM L8 Record Default" within 30 s, scope Global, right tree, no repair prompt, 2 warnings. Not saved. |
| S | not run | |
| N | PASS | INC0010848 "UIBM L other test" here: Save, no Ping, also not in the "..." menu (Compose Email, Create Incident Task, Create Outage, Delete). INC0010846 in `/now/uibm-l7`: Save, no Ping, also not in the "..." menu. INC0010846 in Service Operations Workspace: Save, Create incident task with its three entries, and 7 entries in the "..." menu, no Ping. With the T8/C button also on the instance, one Ping here, not two. The click on Ping changed nothing: `sys_mod_count` of the test incidents is 0. Access with and without `itil`: not run (needs impersonation). |

Console: `QuotaExceededError` from the platform's `shell-bundle.jsdbx` ("Error saving toolbar buttons to storage"). It comes from the full browser storage, see below. No effect on the button.

The answer marks the rows `sys_ux_form_action_layout`, `sys_ux_action_config` and `sys_ux_m2m_action_assignment_action_config` as written without a path A template. They work.

## The Workspaces menu: not seen on screen, and why
The answer says: "The workspace shows in the Workspaces menu after a reload; if not, sign in again." I loaded the L7 and L8 workspaces many times and opened the menu three times (last time 01:18). The new workspaces were not in it; neither was any UIBM workspace newer than UIBM Z1F of 2026-11-28 22:49 (P7 to K7 are missing too). Cause: this browser, not the answer.
- The server gives the right menu: a read of `/api/now/ui/polaris/menu` has "Workspaces > UIBM L7 Workspace" and "Workspaces > UIBM L8 Workspace", each for `/now/...` and `/x/906694/...`.
- The browser's `localStorage` for the instance is full: 5,242,740 characters in 1,211 keys; 41 `sn.polaris...headerMenuItems...` keys hold about 4.05 million of them. The platform cannot store the new menu and shows an old copy. The console says it for another key: `QuotaExceededError ... exceeded the quota`.
- "Sign in again", the answer's next step, is not run (testers must not sign out). I did not clear the storage, because other testers use the same browser.

## Hand fixes
None.

## Prompt problems found
1. Small: the three rows above have no printed path A template; the model had to take the fields of the path C template (this worked).
2. Small: the menu check does not name the full browser storage as a reason.

The problems of round 1 ("undefined" title, choice among 57 pages, the generator's own folders) are fixed.

## Records left
The 34 rows; retrieved set `2a9e465d5a80a1247ed554ee7ebef50a`, local set `a5e7993e83911f50d6401665eeaad3be`. Registry `c2b942e5c2553fc46b74e9e976c2cf87`, page `f876d42bcf2e125cf44a29d16b527f90`, action config `0acad4099262cd786928a9191ec777bd`, assignment `166f6a32c0ca7bc6ceed208206293ca2`, ACL `d78b8c73535bd972baa321ff30d3c30c`. Test incidents INC0010846 "UIBM L8 test" and INC0010848 "UIBM L other test" (made by Table API, not changed later; the answer says "Other test", the rules of this round want the start "UIBM L"). The session's application and update set were not changed.
