# T2 path A (update set XML), result

**Status: PASS.** Tester run 2026-11-30, about 00:44 to 00:48 Denver. dev435256, UI Builder 30.1.12, admin.

## Pre-flight (all read-only, all as the answer expects)
1. `itil` = `282bf1fac6112285017366cb5f867469` (no rebuild). 2. No registry row with path `uibm-w2`. 3. No Global app config "UIBM W2 Counter". 4. UI Builder 30.1.12.

## Checks
| Letter | Status | Note |
|---|---|---|
| I | PASS | Retrieved set "UIBM W2 Counter" `a3d7dfc89762aefb035bdfc4e9bec4b9`. Preview: Collisions 0, Inserted 12, Total 12, no problems. Commit succeeded. Local set `59b2acf6833c1b10d6401665eeaad3ea` complete, 12 `sys_update_xml` rows, log 14 rows, all Info. |
| Q | PASS | `verify_readback.py --alias pdi`: 0/0/0, RESULT clean. ACL `now.uibm-w2.*` active, admin_overrides, allow, read; one role row `itil`. |
| R | PASS | `/now/uibm-w2/home`: heading "0", buttons "+" (primary) and "−" (secondary) side by side (+ at x 0, − at x 57, both y 106). "+" x3 = 3, "−" x1 = 2, "−" x3 more = -1. No console error. |
| B | PASS | Editor URL opens, no repair prompt. Tree: Body > Heading 1, Container 1 > Button 1, Button 2; no extra group node. Client scripts "UIBM W2 Counter Add one" and "... Take away one". Client state parameters: `count`, Number, initial 0. Dialog closed with Cancel; nothing saved. |
| S | not run | No natural change. |
| N | not run | Impersonation is the plan's final step. |

## The answer's untested guesses and how they came out
- "−" label as U+2212, stored as the JSON escape: **works.** The button text read from the shadow DOM is code point `2212`, drawn as a real minus sign (no empty box, no escape text).
- `bundles` / `event_mappings` as `[]`: works.
- Note: the heading shows the negative number with an ASCII hyphen ("-1", code points 2d 31). That is the number formatting of the platform, not the label.

## Hand fixes
None.

## Prompt problems found
None.

## Records left
12 rows of `records.json` (13 with T11/A); retrieved set `a3d7dfc89762aefb035bdfc4e9bec4b9`; local set `59b2acf6833c1b10d6401665eeaad3ea`. Added `readback/` and `readback-after-T11/` (the T2 rows read again after T11/A). No incident read or changed.
