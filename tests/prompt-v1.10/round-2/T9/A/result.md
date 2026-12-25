# T9 path A (update set XML), round 2, result

**Status: PASS** (pre-flight, I, Q, R, B pass; S not run; N: theme part pass, access part not run)

Tester run 2026-12-25, 00:56 to 01:24 Denver. dev435256, admin. Upload, Preview and Commit in my own Chrome tab.

| Letter | Status | Note |
|---|---|---|
| Pre-flight | PASS | All 6 reads of step 1 as the answer expects: path, ACL `now.uibm-l9.*`, experience name and theme name free; `itil` = `282bf1fac6112285017366cb5f867469`; 2 shell theme rows. No rebuild. |
| I | PASS | Retrieved set `d27fe982d4790c57e97e6b1beebb3da2`: Preview "Succeeded in 21 Seconds", Inserted 12, Updated 0, Deleted 0, Collisions 0, 0 rows in `sys_update_preview_problem`. Commit "Succeeded in 3 Seconds" (01:05). Local set `a7f651b683911f50d6401665eeaad3df` complete, 12 `sys_update_xml` rows, `sys_update_set_log` 14 rows, all Info, 0 Error. |
| Q | PASS | 11 read-back commands, all with `-a pdi`: 0 errors, 0 warnings, 0 notes, RESULT clean. ACL active, read, allow, `admin_overrides` true, one role row with `itil`. `parent_app` empty, `root_macroponent` Portal App Shell `1e3d29d9ff9c321033b2ffffffffffa2`. |
| R | PASS | `/now/uibm-l9/home` at 01:15, first load: H1 "Themed page" at x 16, y 72; button "Button" at x 16, y 142, 80 x 32, class `-primary`, background `rgb(0, 121, 107)` = #00796B, white text. Header bar 1070 x 56, `rgb(38, 50, 56)` = #263238, with no visible text or icon. A real click and a real Return key on the button do nothing, as the answer says. No scroll bar. No console error. |
| B | PASS | The answer's editor URL opened at the first load (20 s). No repair prompt, no console error. Tree: Body > Heading 1, Button 1. Red badge "1", as the answer now says; I did not open it. Body padding 16px. Save disabled, not pressed. |
| S | not run | |
| N | theme part PASS, access part not run | Theme: table below. Access (step 5 of the checks) needs impersonation: the last step, alone. |

## Does the theme change this experience only? (paths A and C)
| When (Denver) | `m2m_app_theme` of the shell `c86a62e2...` | `/now/nav/ui/home`: `--now-color--primary-1` / `--now-unified-nav_header--background-color` |
|---|---|---|
| Before, 00:56 to 00:58 | `070175b4...` theme `fad87d2c...` order 0; `a5b075b4...` theme `31bf91ae...` order 1 | `0,128,163` / `3,45,66` |
| After A commit, 01:06 | same 2 rows | not read |
| After A and C, 01:10 to 01:16, and rows again at 01:24 | same 2 rows | `0,128,163` / `3,45,66` |

The two L9 themes (A `e5923c57f3064fbda4bd9f76912b4a66`, C `4747f5e6140f4285bd766609cc5e542d`) have no row in `m2m_app_theme`. The experience UIBM L10 Restricted (both paths) shows primary `0,128,163` after both runs. Not tested: another experience on the Portal App Shell that has no theme of its own.

## Hand fixes
None. I filled in the two paths (`cd` and `T`), as the answer tells the user to do.

## Compared with round 1
Both problems of round 1 are gone: the page has 16px space at the edges, and the answer tells the user about the red badge. The text for a user with no access is now "403: You do not have permissions to access this page."; it still has to be seen in the last step.

## Prompt problems found
None that made a letter fail. The header bar is an empty dark bar (no title, no logo); the answer says only that there is no logo and that header text is not tested.

Not checked: a phone width (the Chrome window is shared with other testers, 1070 x 798).

## Left on the instance
The 12 rows of `records.json` (ids as written), the retrieved set and the local set above. No incident touched.

## Files added
`readback/`, `readback.sh`, `result.md`.
