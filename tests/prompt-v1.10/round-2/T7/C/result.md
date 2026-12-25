# T7 path C (Fluent), round 2, result

**Status: PASS** (pre-flight, I, Q, R, B pass; S not run; N not run; one side check of R, the Workspaces menu, not confirmed on screen)

Tester run 2026-12-25, 00:56 to 01:23 Denver time. dev435256, UI Builder 30.1.12, now-sdk 4.14.3 (project), always with `-a pdi`.

| Letter | Status | Note |
|---|---|---|
| Pre-flight | PASS | Steps 0 and 1: `sys_app` and `sys_scope` empty (scope and name free); UI Builder 30.1.12; company code 906694; path `uibm-l7`, ACL `x.906694.uibm-l7.*`, audience: empty; `itil` one row. Log: `tester/preflight.log`. |
| I | PASS | `npm install`; `new-scope-id`: `ca20722425881f1492c6ebbf02296db9`; build "completed successfully", no ERROR, "the install deletes nothing", 32 files (answer: 32); `check_page.py --copied 42289b55...`: 0 errors, 0 warnings, 86 notes (as the answer says), RESULT clean. Install 01:00: "Installation completed", rollback context `32c5d17e83511f50d6401665eeaad300`. |
| Q | PASS | syslog "Duplicate entry": empty. `sys_metadata` in the scope: 32 rows. `verify_readback.py dist/built-records.json readback --alias pdi`: 0 errors, 0 warnings, 1 note (V02, role by name, the answer says it is normal), RESULT clean. Log: `tester/q.log`. |
| R | PASS | `/x/906694/uibm-l7/home`: "You don't have any dashboards yet". List icon > "Lists" > "UIBM L7 Incidents" > "UIBM L7 Active incidents": 273 rows (other testers were making incidents), columns Number, Short description, Priority, State. A real click on the number INC0010849 opened `/x/906694/uibm-l7/record/incident/c4279db683911f50d6401665eeaad31b` in a tab, with the full form and Save. No "+" in the tab bar. Workspaces menu: see below. |
| B | PASS | The address that the answer's script printed (`.../eff46fc61ff437ddb4ff2518ad8c3926/4504d086db394afba9a8715373adefb2/900ae82626d442f2990b92d48a5bc3c1`) opened "Record Default (Record Default)" within 30 s, right tree, no repair prompt, 2 warnings, banner "Different application scope. The page is in UIBM L7 Fluent.", Save off, as the answer says. Not saved. |
| S | not run | |
| N | not run | The access check of the answer needs impersonation. |

Console: "Unsupported GlideList event: undefined" (2 times) from the platform's analytics bundle when the list is used. Platform script, no effect seen.

## The Workspaces menu: not seen on screen, and why
The answer says: "The workspace shows in the Workspaces menu after a reload; if not, sign in again." I loaded the L7 and L8 workspaces many times and opened the menu three times (last time 01:18). The new workspaces were not in it; neither was any UIBM workspace newer than UIBM Z1F of 2026-11-28 22:49 (P7 to K7 are missing too). Cause: this browser, not the answer.
- The server gives the right menu: a read of `/api/now/ui/polaris/menu` has "Workspaces > UIBM L7 Workspace" and "Workspaces > UIBM L8 Workspace", each for `/now/...` and `/x/906694/...`.
- The browser's `localStorage` for the instance is full: 5,242,740 characters in 1,211 keys; 41 `sn.polaris...headerMenuItems...` keys hold about 4.05 million of them. The platform cannot store the new menu and shows an old copy. The console says it for another key: `QuotaExceededError ... exceeded the quota`.
- "Sign in again", the answer's next step, is not run (testers must not sign out). I did not clear the storage, because other testers use the same browser.

## Hand fixes
None.

## Prompt problems found
The same two small ones as in `../A/result.md` ("Click a row" should say "click the number"; the menu check and a full browser storage). The problems of round 1 are fixed.

## Records left
App "UIBM L7 Fluent" `ca20722425881f1492c6ebbf02296db9` (32 rows): registry `eff46fc61ff437ddb4ff2518ad8c3926`, record page `42289b550e464e5683da6da42dad9152`, ACL `de2aefe41bf578afa64dfd3068dd3ec0`. `node_modules/` deleted.
