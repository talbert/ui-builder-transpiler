# T9 path A (update set XML), result

**Status: PASS** (I, Q, R, B pass; S not run; N: theme part only).

Tester run 2026-11-30, about 11:41 to 11:47 Denver. dev435256, UI Builder 30.1.12, admin. Apply in my own Chrome tab: upload, Preview, Commit.

| Letter | Status | Note |
|---|---|---|
| I | PASS | Retrieved set `f023e8bdefdf408972aaf47628de572a` "UIBM M9 Themed" (the sys_id comes from the file). Preview "Succeeded in 1 Second", Collisions 0, Inserted 12, Total 12, 0 rows in `sys_update_preview_problem`. Commit "Succeeded in 1 Second" at about 11:43. Local set `f94936fa83709b10d6401665eeaad3f3` (state complete). `sys_update_set_log`: 14 rows, all Info. `sys_update_xml`: 12 rows. |
| Q | PASS | `verify_commands.txt` (11 commands, each with `-a pdi`), then `verify_readback.py records.json readback --alias pdi`: 0 errors, 0 warnings, 0 notes, RESULT clean. Route ACL `sys_security_acl` `8d8f5d9bf2fb495d82f788f60687f696` `now.uibm-m9.*`: active, read, allow, admin_overrides true; one `sys_security_acl_role` `2aafd0199ed64c37bdd39406dfae5371` with `itil` `282bf1fac6112285017366cb5f867469`. |
| R | PASS | `/now/uibm-m9/home`, title "UIBM M9 Themed Home \| UIBM M9 Themed \| ServiceNow". Heading "Themed page" (1512 x 30). Button "Button" (`now-button -primary`) background `rgb(0, 121, 107)` = #00796B, text white (80 x 32). `.sn-canvas-header-container --tall` (1512 x 56) background `rgb(38, 50, 56)` = #263238. Root `--now-color--primary-1` = `0, 121, 107`, root `--now-canvas-header-container--background-color` = `38, 50, 56`. Page served alone (no Unified Navigation frame), as the answer said. Console: on a reload, one "Uncaught" exception in `ui-core-bundle.jsdbx` at `handshake` / `i.connect`; it is platform code, not from the rows (the page has no script); not seen on the first load and not seen on T9/C. |
| B | PASS (note) | Answer's editor URL (route sys_id in the route place). First load: tree Body > Heading 1, Button 1, no repair prompt, no extra group node, but the canvas showed "No URL and/or Screen". Second load (same URL): canvas shows "Themed page" and the teal button. I count this as shared load, not the rows (same as v1.4: several loads). Linter: 1 error "Buttons need at least one event to work" (Button 1): the answer's own default (no handler). Save not pressed. A "Did you know?" tip showed; I did not click "Got it". |
| S | not run | No natural change (the answer gives none). |
| N | PASS (theme part) | Shell theme unchanged (table below). Access by impersonation (check 9) is left to the final N step (testers do not impersonate). |

## Platform shell theme (Coral) before and after
| When (Denver) | `m2m_app_theme` for `ux_app` `c86a62e2c7022010099a308dc7c26022` | `/now/nav/ui/home`: `--now-color--primary-1` / `--now-unified-nav_header--background-color` |
|---|---|---|
| Before, 11:42 | Coral `fad87d2ca304121029a4d1aed31e610f` order 0, Polaris `31bf91ae07203010e03948f78ad30095` order 1 | `0,128,163` / `3,45,66` |
| After the A commit, 11:44 | (2 rows, read again at 11:45 and 11:47: same) | `0,128,163` / `3,45,66` |
`--now-canvas-header-container--background-color` is empty on the shell before and after.

## Pre-flight (all as the answer expects)
`sn_ui_builder` 30.1.12; `itil` = `282bf1fac6112285017366cb5f867469` (no sed needed); no registry with path `uibm-m9`; no Global app config "UIBM M9 Themed"; no Global theme "UIBM M9 Themed Theme"; the 4 platform macroponents (Portal App Shell, Page Template, Heading, Button) and the Default theme are present. Easy; the instructions were enough. All commands in the answer carry `-a pdi`.

## The answer's untested guesses and how they came out
The answer marks nothing as untested. Its defaults:
- Portal App Shell with empty `parent_app` and an `m2m_app_config_theme` row (G1): works again; the theme applies only here.
- `variant` `primary` takes the theme's primary colour: yes, `rgb(0, 121, 107)`.
- Label "Button" and no handler: renders; the editor linter flags it (expected).
- `to_update_set.py` notes U12 (empty `parent_app`) and U13 (empty `sys_policy`): no effect on import.
- Check 3 says "the log has 14: start and end added": right, 14 rows.

## Hand fixes
None.

## Prompt problems found
None in this run.

## Records left on the instance
12 Global rows of `records.json` (ids as written), retrieved set `f023e8bdefdf408972aaf47628de572a`, local set `f94936fa83709b10d6401665eeaad3f3`. No incident changed. The session's current application and update set were not changed (I did not use any picker). My Chrome tab was closed. Added `readback/` and `verify_commands.txt` in this folder.

## Read after the results were recorded (gen-notes.md)
The generator lists 9 unclear places. What this run shows about them:
- Note 4 (14.3, no method for the G1 shell check): the answer's untested guess, `getComputedStyle(document.documentElement)` on `/now/nav/ui/home`, works: the value is on `html` (`0,128,163`); the `document.body` fallback was not needed.
- Note 3 (Sections 3.3, 4.1, 4.9, set A `chrome_header`/`chrome_footer` on a Portal App Shell page): the portal shell draws its header `.sn-canvas-header-container` (1512 x 56) and the header colour shows; no harm seen.
- Note 9 (14.1 has no step to record the "before" value): I read it before the commit, as the answer's step 0 says. The prompt should have this step.
- Note 1 (no path A G1 template in Appendix A) and note 2 (field forms differ): the rows imported and read back clean, so the 4.9 snippet was enough here.
- The generator could not run `verify_readback.py` (session permission check); it ran clean here.
