# T5 path A (update set XML), result

**Status: PASS** (I, Q, R, B pass; S not run; N not asked). No hand fix.

Tester run 2026-11-30, about 10:03 to 10:08 Denver. dev435256, UI Builder 30.1.12, admin session (shared). Upload with `sysparm_target=sys_remote_update_set`, Preview, Commit, in my own Chrome tab (closed at the end).

| Letter | Status | Note |
|---|---|---|
| I | PASS | Retrieved set `6242fd08a493356e4bf3532413fc4f12` loaded. Preview "Succeeded in 1 Second", Collisions 0, Total 10, 0 rows in `sys_update_preview_problem`. Commit "Succeeded in 1 Second". Local set `47d2aaf6837c5b10d6401665eeaad30e` complete; `sys_update_xml` 10 rows (= the 10 the answer said); `sys_update_set_log` 12 rows, all Info, no Error. |
| Q | PASS | `verify_readback.py records.json readback --alias pdi`: 0 errors, 0 warnings, 0 notes, RESULT clean. Route ACL `eae75ccfa74c42bc825faaa6746e1aed` `now.uibm-y5.*`: active true, read, ux_route, admin_overrides true, allow, Global; one `sys_security_acl_role` row `8a81d202ee0f453095f38aefcf9319d0` with role `itil` `282bf1fac6112285017366cb5f867469`. |
| R | PASS | `/now/uibm-y5/home`: three cards "One", "Two", "Three" in one row; at 375 px (iframe of the page in my tab) one card per row, full width; padding 16px; titles visible. No console error. Sizes below. |
| B | PASS | Editor URL from the answer opened with no repair prompt. Tree: Body > Container 1 > Heading 1, Container 2 > Heading 2, Container 3 > Heading 3. No extra group node. Save disabled (no change). Only the "Did you know? You can tailor for different form factors" tip showed; I did not click it. |
| S | not run | No natural change for this page. |
| N | not asked | Access by impersonation is for the final N step (testers do not impersonate). |

## Pre-flight (as the answer says)
1. `itil` = `282bf1fac6112285017366cb5f867469` (as expected, no rebuild).
2. `sys_ux_page_registry` `path=uibm-y5^ORpathSTARTSWITHuibm-y5/`: 0 rows (checked before the C install too).
3. `sys_ux_app_config` name "UIBM Y5 Responsive": 0 rows in any scope.
4. `sn_ui_builder` version 30.1.12.
All four by `now-sdk query -a pdi`, read-only. Easy to do; the instructions were enough.

## Card sizes (getBoundingClientRect of `NOW-UXF-PAGE-SIMPLE-CONTAINER`, found through shadow DOM)

| Width | One | Two | Three |
|---|---|---|---|
| 1512 px (wide, all at y 52) | 77.8 x 88 (x 0) | 76.1 x 88 (x 93.8) | 92.4 x 88 (x 185.9) |
| 375 px iframe (y 52 / 156 / 260) | 375 x 88 | 375 x 88 | 375 x 88 |

Gap 16 px in both forms. Computed padding 16px on each card. Heading box 30 px high in both forms (titles visible). **Equal widths in the wide row: no.** Each card is as wide as its title (LAY-016 stays open). The answer said this before the test.

## The answer's untested guesses, and how they came out
- LAY-016 (content-width cards in the row, not equal): confirmed, as the answer said.
- LAY-014 auto-reflow pair (`sys_ux_screen.disable_auto_reflow` true, page false): the row/column switch works.
- Component ids Container `d356d14b...` and Heading `1f6e0643...`, layout template `5832fd4d...` (`[TARGET_VERIFY]`): all render.
- Heading `level` "2": renders, 30 px high titles.
- No `queries` in node styles, only `default`: padding is 16px at both widths.

## Hand fixes
None.

## Prompt problems found
| # | Problem | Section |
|---|---|---|
| A-1 | Check 6 says "narrow the window"; a 375 px iframe of the page in the tester's own tab works the same and does not change the shared window (same as v1.4 T5-2). Note only. | 14.3 |
| A-2 | Check 3 gives the `verify_readback.py` call with `<your alias>` and says the generator saved no command file (no alias in the facts). Correct by CHK-017, but the user must run the tool twice by hand. The generator notes ask for an alias question in 15.1. I saved my own command list with the real alias in `tester/readback-commands.sh`. No file with a literal `<alias>` was saved by this answer. | 14.3, 15.1 |

## Session state
Current application `global` and current update set `0f069bb055b703102ca070799200e85d` were the same before (10:03) and after (10:08). Not changed.

## Records left on the instance
The 10 rows of `records.json` (ids as written), retrieved set `6242fd08a493356e4bf3532413fc4f12`, local set `47d2aaf6837c5b10d6401665eeaad30e`. No incident read or changed.

## Files added in this folder
`readback/` (9 read-back files), `tester/readback-commands.sh` (the read-back commands with the real alias).
