# T3 path A (update set XML), result: PASS

Tester run 2026-11-30, about 13:16 to 13:35 Denver time. dev435256, UI Builder 30.1.12, admin. Upload, Preview and Commit in my own Chrome tab.

| Letter | Status | Note |
|---|---|---|
| I | PASS | Upload loaded "UIBM N3 Incidents" (retrieved set `7843e01c71292363d333fdfe5f6fe87d`, 14 rows). Preview "Succeeded", Collisions 0, 0 rows in `sys_update_preview_problem`. Commit "Succeeded in 1 Second". Local set `e62f8bbe83749b10d6401665eeaad399` complete, application Global, 14 `sys_update_xml` rows, `sys_update_set_log` 16 rows, all Info. |
| Q | PASS | `verify_readback.py ... --global --alias pdi`: 0 errors, 0 warnings, 0 notes, RESULT clean. ACL `now.uibm-n3.*`: active, read, `admin_overrides` true, allow; one role row = `itil` `282bf1fac6112285017366cb5f867469`. |
| R | PASS | `/now/uibm-n3/home`: 10 `now-card` elements; the numbers are the 10 newest active incidents (checked against the Table API, `ORDERBYDESCsys_created_on`). Click on INC0010184 opened `/now/uibm-n3/detail/aa7f433283b49b10d6401665eeaad375`: H1 "INC0010184", "UIBM N3 test card two", "State: In Progress". Click on INC0010183 opened `/detail/c67f8ffe83749b10d6401665eeaad3cb`: H1 "INC0010183", "UIBM N3 test card one", "State: New". No console error. |
| B | PASS | Home editor URL opens, no repair prompt. Tree Body > Repeater 1 > Card Base Container 1 > Heading 1, Stylized text 1; no extra group node; data resource Look Up Records 1. 1 warning: Accessibility, "Provide a concise description ..." on Card Base Container 1. Detail editor URL opens: Heading 1, Stylized text 1, Stylized text 2, and "Missing test values for URL parameters" as the answer says; 1 warning. Save stayed disabled; I pressed nothing. |
| S | not run | No natural change for this test. |
| N | not run | Not asked for T3; testers do not impersonate (access check 8 is left to the final step). |

## Pre-flight (all as the answer expects)
1. `sn_ui_builder` version 30.1.12.
2. No `sys_ux_page_registry` row with path `uibm-n3` (read before the T3/C install, so both paths started free).
3. `itil` = `282bf1fac6112285017366cb5f867469` (same as in the file, no rebuild).
4. No app config "UIBM N3 Incidents".
5. Heading, Stylized text, Card Base Container, Workspace App Shell exist; Look up multiple records `b997a840...` exists; event `8b82bf18...` = `NAV_ITEM_SELECTED`.

I read the pre-flight with `npx now-sdk query ... -a pdi` (the answer allows a now-sdk form for every read) instead of opening the list URLs.

## Stylized text tag
The answer sets `tag` = `p` on all three Stylized text nodes. At run time each one renders a `<p>` in its shadow root (13px, margin 13px 0). The card number is a Heading `level` "2" and renders `<h2>`; the detail number is `level` "1" and renders `<h1>` (height 30 px). The state line is a `<p>` "State: <display value>" from `CONCAT`.

## The answer's untested guesses and how they came out
- "Newest" = by `sys_created_on` desc: works; the list matched the API order. INC0010174 and INC0010175 share the same created second; the page shows 0010174 before 0010175 (tie order not fixed).
- Direct `EVENT` target to `NAV_ITEM_SELECTED` with `REPEATER_ITEM_BINDING ["sys_id","value"]`: works, the detail gets the clicked incident.
- Detail look-up `CONCAT("sys_id=", props.sysId)`, `limit` 1, read `results[0]`: works.
- Editor trees and the "Missing test values" notice: as the answer says.

## Notes on the answer's steps
- All URLs use `<instance>`. That is the host name, not an alias; the user must fill it. OK.
- Read-back default (check 3) is "open each URL and save the page as a file". The macroponent page is 22 KB; I fetched all nine JSONv2 URLs in the browser (all answered, sizes 575 to 22412 bytes), but saved the files with the answer's other form: the commands of `readback_commands_global.sh` (they hold `-a pdi`), run as `npx now-sdk` from the T3/C project, then `verify_readback.py --global --alias pdi`. The answer offers this form, so this is not a hand fix.
- `readback_commands_global.sh` holds `-a pdi` on all 9 commands; no placeholder, no invented alias.
- The uploaded set shows "Loaded 2026-11-30 12:05:43" (the generator's time, written into the XML), not the upload time. Harmless, but it can confuse a user who looks for the newest set.

## Hand fixes
None.

## Prompt problems found
- P51 note "repeater form still untested" (13.2) is still in the prompt; this answer did not flag it, path C did.
- The editor check (14.3) names "Missing test values" but not the Accessibility warning on a clickable Card Base Container that always comes.
- P35: no rule for ties in "newest".
- 15.4: the checks do not ask for two test incidents in different states. I made them myself.

## Records left on the instance
The 14 rows of `records.json` (ids as written), retrieved set `7843e01c71292363d333fdfe5f6fe87d`, local set `e62f8bbe83749b10d6401665eeaad399`. Test incidents (shared with T3/C): INC0010183 "UIBM N3 test card one" (New, `c67f8ffe83749b10d6401665eeaad3cb`) and INC0010184 "UIBM N3 test card two" (In Progress, `aa7f433283b49b10d6401665eeaad375`). Added folder `readback/`. The session's current application (Global) and update set (Default [Global]) were not changed.
