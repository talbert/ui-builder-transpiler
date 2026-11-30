# T9 path A (update set XML), result

**Status: PASS** (I, Q, R, B pass; S not run; N theme part pass)

Tester run 2026-11-30, about 15:36 to 15:41 Denver. dev435256, UI Builder 30.1.12, admin. Upload, Preview and Commit in my own Chrome tab.

| Letter | Status | Note |
|---|---|---|
| I | PASS | Retrieved set "UIBM H9 Themed" `af9b3411aaaa4434d681aee5ac1f791d`: Preview "Succeeded in 1 Second", Collisions 0, Total 12, 0 rows in `sys_update_preview_problem`. Commit "Succeeded in 6 Seconds". Local set `d40f27f6837c9b10d6401665eeaad3e9` state complete; `sys_update_xml` 12 rows (the number `to_update_set.py` printed); `sys_update_set_log` 14 rows, all Info, no Error. |
| Q | PASS | `readback_global.txt` (global `now-sdk` 4.14.2, `-a pdi` in all 11 commands) then `verify_readback.py ... --global --alias pdi`: 0 errors, 0 warnings, 0 notes, RESULT clean. Route ACL `now.uibm-h9.*`: active, `read`, admin_overrides true, decision_type allow; one `sys_security_acl_role` row with `itil` `282bf1fac6112285017366cb5f867469`. Registry `parent_app` empty, `root_macroponent` = Portal App Shell. |
| R | PASS | `/now/uibm-h9/home` at 15:39: H1 "Themed page", one button "Themed button" (138 x 32, class `-primary`), background `rgb(0, 121, 107)` = #00796B. `.sn-canvas-header-container --tall` (1512 x 56) background `rgb(38, 50, 56)` = #263238. Root `--now-color--primary-1` = `0, 121, 107`. No Unified Navigation frame. No console error after a reload. |
| B | PASS (note) | Answer's editor URL (registry / route sys_id / screen) opened at the first load (about 20 s). No repair prompt. Tree: Body > Heading 1, Button 1, no extra group node. Scope "Global". 1 linter error "Buttons need at least one event to work" (Button 1, Functionality): the button has no handler because the request names no action. Save not pressed. |
| S | not run | No natural editor change (the page has no behaviour to change). |
| N | PASS (theme part) | The theme did not reach the platform shell (table below). Access by impersonation (answer check 8) is left to the final N step; testers do not impersonate. |

## Pre-flight (answer step 0), all with global `now-sdk ... -a pdi`, 15:36
1. `sn_ui_builder` version 30.1.12.
2. `itil` = `282bf1fac6112285017366cb5f867469` (same as in the file; no rebuild).
3. `sys_ux_page_registry` path `uibm-h9` or child: empty (free).
4. `sys_security_acl` `now.uibm-h9.*` (I also read `x.906694.uibm-h9.*`): empty (free).
5. App config and theme names starting "UIBM H9": empty in all scopes (free).
6. Portal App Shell `1e3d29d9…` and Default theme `a309795…`: one row each.
7. Shell theme baseline: see the table below.

All easy to do. The answer gives each read as a list URL and the main ones as `now-sdk -a pdi` commands.

## Platform shell theme (Coral) before and after
| When (Denver) | `m2m_app_theme` for Unified Navigation `c86a62e2…` | `/now/nav/ui/home`: `--now-color--primary-1` / `--now-unified-nav_header--background-color` |
|---|---|---|
| Before, 15:36 to 15:37 | Coral `fad87d2c…` order 0, Polaris `31bf91ae…` order 1 | `0,128,163` / `3,45,66` |
| After A commit, 15:39 | (not read) | `0,128,163` / `3,45,66` |
| After C install, 15:41 to 15:42 | same 2 rows (`070175b4…`, `a5b075b4…`) | `0,128,163` / `3,45,66` |

## Untested guesses in the answer and how they came out
- Label "Themed button" and `variant` primary for a button with no action (P6): the label shows and the primary variant takes the theme colour. The editor linter flags the button with no event (1 error); a note, not a repair.
- `chrome_header` / `chrome_footer` with the A.1 values on the Portal App Shell: the header bar is drawn (1512 x 56) and takes `--now-canvas-header-container--background-color`.
- A9 (global `now-sdk`) not answered, so list URLs are the default and `now-sdk` commands are the option. Both files hold the real host and `-a pdi`. I used the commands.

## Hand fixes
None.

## Saved command files and the alias
`readback_global.txt`: 11 `now-sdk` commands, all with `-a pdi`. `readback_urls.txt`: 11 URLs with the real host `dev435256.service-now.com`. No placeholder and no invented alias.

## Prompt problems found
None that made a letter fail. Small: the answer's check 1 query to find the local set is fine; the `sys_update_set_log` has no status other than Info here.

## Notes
- The retrieved set shows Loaded 14:28:23 (from the file's own fields), about 10 minutes before my upload. As in v1.8, this is not another upload (only one set of this name).
- The session's current application and update set were not changed.

## sys_ids created
All 12 rows of `records.json` (ids as written), plus retrieved set `af9b3411aaaa4434d681aee5ac1f791d` and local set `d40f27f6837c9b10d6401665eeaad3e9`. No incident changed.

## Files added in this folder
`readback/` (11 JSON files from `readback_global.txt`).
