# T8 path C (Fluent), round 2, result

**Status: PASS (with N)** (pre-flight, I, Q, R, B, N pass; S not run; access by role not run; one side check of R, the Workspaces menu, not confirmed on screen)

Tester run 2026-12-25, 00:59 to 01:23 Denver time. dev435256, UI Builder 30.1.12, now-sdk 4.14.3 (project), always with `-a pdi`.

| Letter | Status | Note |
|---|---|---|
| Pre-flight | PASS | Steps 0 and 1: scope and name free; UI Builder 30.1.12; company code 906694; path `uibm-l8`, ACL `x.906694.uibm-l8.*`, `action_name` `uibm_l8_ping`: empty; `itil` one row. Log: `tester/preflight.log`. |
| I | PASS | `npm install`; `new-scope-id`: `461ba1915bb073be50c76fc84393f3f1`; build "completed successfully", no ERROR, "the install deletes nothing", 36 files (answer: 36); `check_page.py --copied e08e7fcc...`: 0 errors, 0 warnings, 86 notes (as the answer says), RESULT clean. Install 01:01: "Installation completed", rollback context `c206dd3a83511f50d6401665eeaad319`. |
| Q | PASS | syslog "Duplicate entry": empty. `sys_metadata`: 36 rows. `verify_readback.py dist/built-records.json readback --alias pdi`: 0 errors, 0 warnings, 8 notes (V02 role by name; V06 `order` = 1000 filled on 7 page properties), RESULT clean. `specificity` = 21, `experience_restricted` = true. Log: `tester/q.log`. |
| R | PASS | `/x/906694/uibm-l8/home` opens. `/simplelist/incident` (title "undefined", as the answer says): a real click on the number INC0010847 "UIBM L8 test C" opened `/x/906694/uibm-l8/record/incident/bb1759b683911f50d6401665eeaad36c` with "Save" and "UIBM L8 Ping" side by side. A real click on Ping: blue info message "Ping". List page > "Lists": "No lists available", as the answer says. No "+" in the tab bar. No page hung on "Loading..." this time. Workspaces menu: see below. |
| B | PASS | The printed address (`.../af16b362f0879f5266ab6dd4a9746b4c/28d592f4d1834f7fbb0c54782de75345/2d36d78c380d4ffbbc926879c49725b4`) opened "Record Default (Record Default)" within 30 s, right tree, no repair prompt, 2 warnings, banner "The page is in UIBM L8 Fluent.", Save off. Not saved. |
| S | not run | |
| N | PASS | INC0010848 "UIBM L other test" here: Save, no Ping, also not in the "..." menu. INC0010847 in `/x/906694/uibm-l7`: Save, no Ping, also not in the "..." menu. INC0010847 in Service Operations Workspace: its own buttons, no Ping, also not in the "..." menu. INC0010846 here, with the T8/A button also on the instance: exactly one Ping. The click changed nothing (`sys_mod_count` 0). Access with and without `itil`: not run (needs impersonation). |

Console: `QuotaExceededError` from `shell-bundle.jsdbx` (full browser storage, see below) and "Unsupported GlideList event: undefined" from the analytics bundle. Platform scripts, no effect on the page seen.

## The Workspaces menu: not seen on screen, and why
The answer says: "The workspace shows in the Workspaces menu after a reload; if not, sign in again." I loaded the L7 and L8 workspaces many times and opened the menu three times (last time 01:18). The new workspaces were not in it; neither was any UIBM workspace newer than UIBM Z1F of 2026-11-28 22:49 (P7 to K7 are missing too). Cause: this browser, not the answer.
- The server gives the right menu: a read of `/api/now/ui/polaris/menu` has "Workspaces > UIBM L7 Workspace" and "Workspaces > UIBM L8 Workspace", each for `/now/...` and `/x/906694/...`.
- The browser's `localStorage` for the instance is full: 5,242,740 characters in 1,211 keys; 41 `sn.polaris...headerMenuItems...` keys hold about 4.05 million of them. The platform cannot store the new menu and shows an old copy. The console says it for another key: `QuotaExceededError ... exceeded the quota`.
- "Sign in again", the answer's next step, is not run (testers must not sign out). I did not clear the storage, because other testers use the same browser.

## Hand fixes
None.

## Prompt problems found
1. Small: the answer explains the note V02 of the read-back, but not the 7 notes V06 (`order` = 1000 filled on the page properties). They do no harm.
2. Small: the menu check does not name the full browser storage as a reason.

The problems of round 1 are fixed.

## Records left
App "UIBM L8 Fluent" `461ba1915bb073be50c76fc84393f3f1` (36 rows): registry `af16b362f0879f5266ab6dd4a9746b4c`, record page `e08e7fcc0ce04328b0eb8ea9c64573c9`, action config `6090fc789715f4772b1a9e7f8f8c7806`, assignment `1503fb4a472fa706f180859c274543ee`, ACL `46df7da2b3555361aaf30643c5ebed30`. Test incident INC0010847 "UIBM L8 test C" (made by Table API, not changed later). `node_modules/` deleted.
