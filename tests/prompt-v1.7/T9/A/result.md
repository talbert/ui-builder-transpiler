# T9 path A (update set XML), result

**Status: PASS** (I, Q, R, B pass; S not run; N: theme part only).

Tester run 2026-11-30, about 13:20 to 13:27 Denver. dev435256, UI Builder 30.1.12, admin. Apply in my own Chrome tab: upload, Preview, Commit.

| Letter | Status | Note |
|---|---|---|
| I | PASS | Retrieved set `66d763c9128c9aa05a67896d27611d24` "UIBM N9 Themed" (the sys_id comes from the file). Preview "Succeeded in 1 Second", Collisions 0, Total 12, 0 rows in `sys_update_preview_problem`. Commit "Succeeded in 1 Second" at about 13:21. Local set `4fcf0bb283b49b10d6401665eeaad38e` (Global, state complete). `sys_update_set_log`: 14 rows, all Info (the answer said 12 + 2 start/end: right). `sys_update_xml`: 12 rows. |
| Q | PASS | The answer's `readback_global_commands.txt` (11 commands, each with `-a pdi`; a global `now-sdk` 4.14.2 is on this Mac, so I used the answer's global form), then `verify_readback.py records.json readback --global --alias pdi`: 0 errors, 0 warnings, 0 notes, RESULT clean. Route ACL `sys_security_acl` `4e7ba9624c54418c98323106e5ae4a19` `now.uibm-n9.*`: active, read, allow, admin_overrides true; one `sys_security_acl_role` `f989eb5a4aac4ff693b9a487bab2b4fb` with `itil` `282bf1fac6112285017366cb5f867469`. |
| R | PASS | `/now/uibm-n9/home`, title "UIBM N9 Themed Home \| UIBM N9 Themed \| ServiceNow". Heading "Themed page" (1512 x 30). Button "Themed button" (`now-button -primary`, 138 x 32): background `rgb(0, 121, 107)` = #00796B, text white. `.sn-canvas-header-container --tall` (1512 x 56): background `rgb(38, 50, 56)` = #263238. Root `--now-color--primary-1` = `0, 121, 107`; root `--now-canvas-header-container--background-color` = `38, 50, 56`. No Unified Navigation frame (as the answer said). No console error. |
| B | PASS (note) | The answer's editor URL (registry / route sys_id / screen). Opened at the first load (about 20 s), no repair prompt. Tree: Body > Heading 1, Button 1; no extra group node. Canvas shows "Themed page" and the teal button. Linter: 1 error "Buttons need at least one event to work" (the answer's own default: no handler). A "Did you know?" tip showed; not clicked. Save not pressed. |
| S | not run | No natural change (the answer gives none). |
| N | PASS (theme part) | Shell theme unchanged (table below). Access by impersonation (check 8) is left to the final N step (testers do not impersonate). |

## Platform shell theme (Coral) before and after
| When (Denver) | `m2m_app_theme` for `ux_app` `c86a62e2c7022010099a308dc7c26022` | `/now/nav/ui/home`: `--now-color--primary-1` / `--now-unified-nav_header--background-color` |
|---|---|---|
| Before, 13:21 | Coral `fad87d2ca304121029a4d1aed31e610f` order 0, Polaris `31bf91ae07203010e03948f78ad30095` order 1 | `0,128,163` / `3,45,66` |
| After the A commit, 13:22 | (not read between) | `0,128,163` / `3,45,66` |
| After the C install, 13:24 | same 2 rows | `0,128,163` / `3,45,66` |
`--now-canvas-header-container--background-color` is empty on the shell each time.

## Pre-flight (all as the answer expects)
Read with `now-sdk query ... -a pdi` (the same reads as the answer's list URLs). `itil` = `282bf1fac6112285017366cb5f867469` (no sed needed); no registry with path `uibm-n9`; no app config "UIBM N9 Themed" and no theme "UIBM N9 Themed Theme" (in any scope); `sn_ui_builder` 30.1.12. Easy; the instructions were enough. The answer's URLs carry `<instance>` (it does not know the instance name, and says so); the saved command file carries `-a pdi`.

## The answer's untested guesses and how they came out
The answer marks nothing as untested. Its defaults:
- Portal App Shell with empty `parent_app` and an `m2m_app_config_theme` row (G1): works; the theme applies only here.
- `variant` `primary` takes the theme primary colour: yes, `rgb(0, 121, 107)`.
- Header key `--now-canvas-header-container--background-color`: yes, the portal header is `rgb(38, 50, 56)`.
- No handler on the button: renders; the editor linter flags it (expected).
- Notes U12 (empty `parent_app`) and U13 (empty `sys_policy`): no effect on import.
- Check 2 says 12 rows and 2 more log rows: right (12 / 14).

## Hand fixes
None.

## Prompt problems found
None in this run.

## Records left on the instance
12 Global rows of `records.json` (ids as written), retrieved set `66d763c9128c9aa05a67896d27611d24`, local set `4fcf0bb283b49b10d6401665eeaad38e`. No incident changed. The session's current application and update set were not changed (no picker used; the editor showed "Global"). Added `readback/` in this folder.

## Read after the results were recorded (gen-notes.md)
- Note 1 (instance placeholder): `readback_urls.txt` holds `https://<instance>.service-now.com` in all 11 URLs, and the answer's own URLs use `<instance>`. It is not an alias placeholder (the alias rule is kept: the saved now-sdk file holds `-a pdi`), and the answer says plainly to replace it. I used the global now-sdk form, so it did not block me. A user on the URL path must edit 11 lines by hand. The prompt has no ask-first question for the instance name (Sections 14.1, 15.1; tool `verify_readback.py --urls`).
- Note 4 (header with set A `chrome_header` on the Portal App Shell): the portal shell draws `.sn-canvas-header-container` (1512 x 56) and the colour shows.
- Note 8 (no method for the shell read): the answer's `getComputedStyle(document.documentElement)` line works on `/now/nav/ui/home`.
- Note 3 (no frame is a trade-off the user should hear): the answer says it, and asks it as question 1.
