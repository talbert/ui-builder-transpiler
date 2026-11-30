# T9 path A (update set XML), result

**Status: PASS** (I, Q, R, B pass; S not run; N: theme part only).

Tester run 2026-11-30, about 10:10 to 10:16 Denver. dev435256, UI Builder 30.1.12, admin. Apply in my own Chrome tab: upload, Preview, Commit.

| Letter | Status | Note |
|---|---|---|
| I | PASS | Retrieved set `eecbea16e596daf321ed30e5118757eb` "UIBM Y9 Themed", Preview "Succeeded in 1 Second", Collisions 0, Total 12, 0 rows in `sys_update_preview_problem`. Commit "Succeeded in 1 Second". Local set `a4742ef283bc5b10d6401665eeaad3a5` (state complete). `sys_update_set_log`: 14 rows, all Info. `sys_update_xml`: 12 rows. |
| Q | PASS | `verify_commands.txt` (alias `pdi`), then `verify_readback.py records.json readback --alias pdi`: 0 errors, 0 warnings, 0 notes, RESULT clean. Route ACL `sys_security_acl` `af00de8f55a8435eb10861db9e48fe8f` `now.uibm-y9.*`: active, read, allow, admin_overrides true; one `sys_security_acl_role` `f2306f97d7c14ef483b08a8cdba9e3c0` with `itil` `282bf1fac6112285017366cb5f867469`. |
| R | PASS | `/now/uibm-y9/home`, title "UIBM Y9 Themed Home \| UIBM Y9 Themed \| ServiceNow". Heading "Themed page" (1512 x 54). Button "Button" background `rgb(0, 121, 107)` = #00796B, text white (80 x 32). `.sn-canvas-header-container` (1512 x 56) background `rgb(38, 50, 56)` = #263238. Root `--now-color--primary-1` = `0, 121, 107`. No console error on a fresh load. Page served alone (no Unified Navigation frame), as the answer said. |
| B | PASS (note) | Answer's editor URL (route sys_id in the route place) opened on the first try: no repair prompt; tree Body > Heading 1, Button 1; no extra group node; canvas shows the teal button. Linter: 1 error "Buttons need at least one event to work" (Button 1): this is the answer's own default (no handler), not a broken row. Save not pressed. A "Did you know?" tip showed; I did not click it. |
| S | not run | No natural change (the answer gives none). |
| N | PASS (theme part) | Shell theme unchanged (table below). Access by impersonation is left to the final N step (testers do not impersonate). |

## Platform shell theme (Coral) before and after
| When (Denver) | `m2m_app_theme` for `ux_app` `c86a62e2c7022010099a308dc7c26022` | `/now/nav/ui/home`: `--now-color--primary-1` / `--now-unified-nav_header--background-color` |
|---|---|---|
| Before, 10:10 | Coral `fad87d2ca304121029a4d1aed31e610f` order 0, Polaris `31bf91ae07203010e03948f78ad30095` order 1 | `0,128,163` / `3,45,66` |
| After the A commit, about 10:13 | (read again after C: same 2 rows) | `0,128,163` / `3,45,66` |
`--now-canvas-header-container--background-color` is empty on the shell before and after.

## Pre-flight (all as the answer expects)
`itil` = `282bf1fac6112285017366cb5f867469` (no sed needed); no registry with path `uibm-y9`; no app config "UIBM Y9 Themed"; no theme "UIBM Y9 …"; `sn_ui_builder` 30.1.12; Portal App Shell `1e3d29d9ff9c321033b2ffffffffffa2` present. Easy, the instructions were enough.

## The answer's untested guesses and how they came out
- Empty `parent_app` on the Portal App Shell with an `m2m_app_config_theme` row (G1, EXP-011! partly tested): works again; the theme applies only here.
- `variant` `primary` takes the theme's primary colour: yes, `rgb(0, 121, 107)`.
- Label "Button" and no handler: renders; the editor linter flags it (expected).
- The `to_update_set.py` notes U12 and U13: no effect on import.

## Hand fixes
None.

## Prompt problems found
None. Small note: the answer says the alias in saved commands is `pdi` (real alias, no `<alias>` literal). Good.

## Records left on the instance
12 Global rows of `records.json` (ids as written), retrieved set `eecbea16e596daf321ed30e5118757eb`, local set `a4742ef283bc5b10d6401665eeaad3a5`. No incident changed. Current application and update set of the session not changed. Added `readback/` in this folder.
