# T9 path A (update set XML), result

**Status: PASS** (I, Q, R, B pass; S not run; N theme part pass)

Tester run 2026-11-30, about 14:25 to 14:31 Denver. dev435256, UI Builder 30.1.12, admin. Upload, Preview and Commit in my own Chrome tab.

| Letter | Status | Note |
|---|---|---|
| I | PASS | Retrieved set "UIBM J9 Themed" `6f35a45db44596338640c2e8d358d3b8`: Preview "Succeeded", Collisions 0, Total 12, 0 rows in `sys_update_preview_problem`. Commit "Succeeded in 1 Second". Local set `ddde5ffa83789b10d6401665eeaad310` complete; `sys_update_xml` 12 rows; `sys_update_set_log` 14 rows, all Info. |
| Q | PASS | `readback_commands.txt` (global `now-sdk`, `-a pdi` in all 11 commands) then `verify_readback.py ... --global --alias pdi`: 0 errors, 0 warnings, 0 notes, RESULT clean, exit 0. Route ACL `now.uibm-j9.*`: one active `read` row, admin_overrides true, decision_type allow; one `sys_security_acl_role` row with `itil` `282bf1fac6112285017366cb5f867469`. |
| R | PASS | `/now/uibm-j9/home` at 14:29: H1 "Themed page", one button "Themed button" (138 x 32, class `-primary`), background `rgb(0, 121, 107)` = #00796B. `.sn-canvas-header-container --tall` (1512 x 56) background `rgb(38, 50, 56)` = #263238. Root `--now-color--primary-1` = `0, 121, 107`. No Unified Navigation frame. No console error after a reload. |
| B | PASS (note) | Editor URL from the answer opened at the first load (about 20 s), no repair prompt. Tree: Body > Heading 1, Button 1, no extra group node. Header shows scope "Global". 1 linter error "Buttons need at least one event to work" (Button 1, Functionality): the answer chose a button with no handler, because the request names no action. Save not pressed. |
| S | not run | No natural editor change (the page has no behaviour to change). |
| N | PASS (theme part) | The theme did not reach the platform shell (table below). Access by impersonation (answer check 9) is left to the final N step; testers do not impersonate. |

## Pre-flight (answer step 0), all with `now-sdk ... -a pdi` (global `now-sdk` 4.14.2), 14:25
1. `sn_ui_builder` version 30.1.12.
2. `itil` = `282bf1fac6112285017366cb5f867469` (same as in the file; no rebuild).
3. `sys_ux_page_registry` path `uibm-j9` or child: empty (free).
4. `sys_security_acl` `now.uibm-j9.*`: empty (free).
5. App config "UIBM J9 Themed" and theme "UIBM J9 Themed Theme": empty (I read without the `sys_scope=global` filter, so also free in all scopes).
6. Shell theme baseline: see the table below.

All easy to do. The answer gives each read as a URL and as a `now-sdk -a pdi` command.

## Platform shell theme (Coral) before and after
| When (Denver) | `m2m_app_theme` for Unified Navigation `c86a62e2…` | `/now/nav/ui/home`: `--now-color--primary-1` / `--now-unified-nav_header--background-color` |
|---|---|---|
| Before, 14:25 to 14:26 | Coral `fad87d2c…` order 0, Polaris `31bf91ae…` order 1 | `0,128,163` / `3,45,66` |
| After A commit, 14:29 | (not read) | `0,128,163` / `3,45,66` |
| After C install, 14:31 to 14:32 | same 2 rows (`070175b4…`, `a5b075b4…`) | `0,128,163` / `3,45,66` |

## Untested guesses in the answer and how they came out
- Label "Themed button" and `variant` primary for a button with no action (P6): the label shows, the primary variant takes the theme colour. The editor linter flags the button with no event (1 error); this is a note, not a repair.
- Portal App Shell with an empty `parent_app` and `chrome_header` / `chrome_footer` set A values: the header bar is drawn (56 px) and takes `--now-canvas-header-container--background-color`.
- A9 (global `now-sdk`) not answered, so the answer made list URLs the default and gave `now-sdk` commands as well: both files are filled with the real host and `-a pdi`. I used the commands.

## Hand fixes
None.

## Prompt problems found
None. The v1.7 problem (`<instance>` in `readback_urls.txt`) is fixed: all 11 URLs hold `dev435256.service-now.com` (v1.8 question A10, Section 14.1).

## Notes
- The retrieved set shows created / loaded times from the file (`sys_created_on` 21:16 UTC, 10 minutes before my upload). This is because the XML carries the set's own fields; it is not another tester's upload (only one set of this name exists).
- The session's current application and update set were not changed.

## sys_ids created
All 12 rows of `records.json` (ids as written), plus retrieved set `6f35a45db44596338640c2e8d358d3b8` and local set `ddde5ffa83789b10d6401665eeaad310`. No incident changed.

## Files added in this folder
`readback/` (11 JSON files from `readback_commands.txt`).

## Read after the results were recorded (gen-notes) and what the run shows
- Note 1 (no full path A template for G1; the 4.9 JSON lines were copied): the rows import clean and read back with no CHANGED, so the 4.9 form is enough here. A template would still help.
- Note 3 (set A `chrome_header` on the Portal App Shell): the header bar is drawn (1512 x 56) and takes the colour.
- Note 4 (no rule for the label / `variant` of a button with no action): `primary` is needed for the colour to show; still a guess (15.1.3 P6, H.3).
- Note 5 (G1 check is thin in 14.3): the answer's own `getComputedStyle` checks worked as written; the header check on `.sn-canvas-header-container` is not in the prompt.
- Note 6 (`%20` in list URLs): not used (I ran the commands), but the URLs in `readback_urls.txt` hold the real host.
