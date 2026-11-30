# T1 path A (update set XML), result

**Status: PASS.** Tester run 2026-11-30, about 00:40 to 00:44 Denver. dev435256, UI Builder 30.1.12, admin.

## Pre-flight (all read-only, all as the answer expects)
1. UI Builder version: 30.1.12.
2. Path `uibm-w1`: no `sys_ux_page_registry` row with this path (or `uibm-w1/...`).
3. `itil` sys_id: `282bf1fac6112285017366cb5f867469` (same as in the file, no rebuild).
4. App config "UIBM W1 Hello" in Global: none.

## Checks
| Letter | Status | Note |
|---|---|---|
| I | PASS | Upload with `sysparm_target`, retrieved set "UIBM W1 Hello" `d58969f52beab82147757ab2c41c5d92`. Preview: Succeeded, Collisions 0, Total 10, no preview problems. Commit: "Succeeded in 1 Second". Local set `def168b2833c1b10d6401665eeaad367` complete, 10 `sys_update_xml` rows, log 12 rows, all Info. |
| Q | PASS | `verify_readback.py --alias pdi`: 0 errors, 0 warnings, 0 notes, RESULT clean. ACL `now.uibm-w1.*`: active, admin_overrides true, decision_type allow, operation read; one role row = `itil`. |
| R | PASS | `/now/uibm-w1/home` shows the heading "Hello from W1" in the Unified Navigation frame. No console error. |
| B | PASS | Editor URL of check 7 opens "UIBM W1 Hello Home", no repair prompt. Tree: Body > Heading 1, no extra group node. Save disabled (nothing changed). |
| S | not run | No natural change for a one-heading page. |
| N | not run | Check 8 needs impersonation. Testers do not impersonate; the plan's final step does it. |

## The answer's untested guesses and how they came out
- `bundles` and screen `event_mappings` written as `[]` (not `""`): import clean, read back as written, editor opens. Works.
- Nothing else was marked as a guess.

## Hand fixes
None.

## Prompt problems found
None new. Small: the retrieved set shows "Loaded 2026-11-29 23:16:40" and `sys_created_on` 07:16 UTC, which is the generation time in the file, not the upload time (known since v1.2; not a prompt problem).

## Records left
10 rows of `records.json`; retrieved set `d58969f52beab82147757ab2c41c5d92`; local set `def168b2833c1b10d6401665eeaad367`. Added `readback/`. No incident read or changed.
