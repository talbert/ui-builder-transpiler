# T1 path A (update set XML), result

Tester run 2026-11-30, about 11:50 to 11:54 Denver. dev435256, UI Builder 30.1.12, admin.

**Status: PASS.**

| Letter | Status | Note |
|---|---|---|
| Pre-flight | PASS | 0a: no `sys_ux_page_registry` row with path `uibm-m1`. 0b: `itil` = `282bf1fac6112285017366cb5f867469` (as written, no rebuild). 0c: no Global app config "UIBM M1 Hello". |
| I | PASS | Upload by `/upload.do?...&sysparm_target=sys_remote_update_set`; retrieved set "UIBM M1 Hello" `cf9e411c9e1861a3835821667a008adb`. Preview: Succeeded, Collisions 0, Total 10, 0 rows in `sys_update_preview_problem`. Commit at 11:52:36: "Succeeded". Local set `f16bfa7e83b09b10d6401665eeaad391` complete; `sys_update_xml` 10 rows (the answer says 10); `sys_update_set_log` 12 rows, all Info. |
| Q | PASS | Ran `verify_commands.sh` (9 commands, all `-a pdi`), then `verify_readback.py records.json readback --alias pdi`: 0 errors, 0 warnings, 0 notes, RESULT clean. ACL `4db1f03729fa4b6b8fdf1fac2b111417`: active, read, admin_overrides true, allow; role row `ea54ade8...` = `itil`. Page: `bundles` `[]`; heading `propertyValues` = `label`, `level` ("1"); screen `event_mappings` `[]`. |
| R | PASS | `/now/uibm-m1/home`: heading "Hello from M1" under the Unified Navigation header; tab title "UIBM M1 Hello Home \| UIBM M1 Hello". No console error. |
| B | PASS | Editor URL from the answer (registry / route sys_id / screen): opens, no repair prompt; tree Body > Heading 1, no extra group node. Save disabled. Not saved. |
| S | not run | no natural change |
| N | not run | needs impersonation (final step of the plan) |

Note: the retrieved set form shows "Loaded 2026-11-30 10:25:31" (the `sys_created_on` is 18:25:31 UTC, before my upload at about 18:52 UTC). Known: the loaded time comes from the file.

## Alias
The request gave `pdi`. Every command in the answer and in `verify_commands.sh` has `-a pdi`. `--check-commands verify_commands.sh`: clean.

## The answer's untested guesses
- `itil` base-system sys_id: confirmed.
- Heading `level` "1" written (the default): renders as H1. Fine.
- The answer says nothing is untested; true for what I saw.

## Hand fixes
None.

## Prompt problems found
None.

## Records on the instance
10 rows of `records.json`; retrieved set `cf9e411c9e1861a3835821667a008adb`; local set `f16bfa7e83b09b10d6401665eeaad391`. Files added here: `readback/`.
