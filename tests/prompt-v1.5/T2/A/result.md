# T2 path A (update set XML), result

Tester run 2026-11-30, about 10:13 to 10:21 Denver. dev435256, UI Builder 30.1.12, admin.

**Status: PASS.**

| Letter | Status | Note |
|---|---|---|
| Pre-flight | PASS | 1: 30.1.12. 2: `itil` = `282bf1fa...` (no rebuild). 3: no path `uibm-y2`. 4: no Global app config "UIBM Y2 Counter". 5: no ACL `now.uibm-y2.*`. |
| I | PASS | Upload; retrieved set "UIBM Y2 Counter" `df4422e24f98cd83d76ab135b271b833` (Loaded shows 09:49 Denver, from an earlier load or the file; state was "Previewed", not committed). Preview again: Collisions 0, Total 12. Commit at about 10:19:36: "Succeeded in 1 Second". Local set `9b16eefe83bc5b10d6401665eeaad355` complete; `sys_update_xml` 12 rows; log 14 rows, 0 not Info. |
| Q | PASS | `verify_commands.txt` (10 commands, all `-a pdi`, a real alias) then `verify_readback.py ... --alias pdi`: 0/0/0, RESULT clean. ACL `0ac8c78b...` active, read, `ux_route`, admin_overrides, allow; role `itil`. `bundles` `[]`, screen `event_mappings` `[]`. Buttons: `label` + `tooltipContent` only (no `variant`: default `secondary`, H.3). |
| R | PASS | `/now/uibm-y2/home`: "0", then "+" and "−" stacked (each 32 px high). "+" x2 -> 2; "−" x3 -> -1. No console error. The "−" (U+2212) shows right. |
| B | PASS | Editor: no repair prompt; tree Body > Heading 1, Button 1, Button 2; client scripts "UIBM Y2 Counter Add one" / "Take away one". Save disabled. |
| S | not run | no natural change |
| N | not run | needs impersonation |

## The answer's untested guesses
- U+2212 label written as a JSON escape: renders "−". Confirmed.
- `itil` base-system sys_id: confirmed.

## Hand fixes
None.

## Prompt problems found
None.

## Records on the instance
12 rows; retrieved set `df4422e24f98cd83d76ab135b271b833`; local set `9b16eefe83bc5b10d6401665eeaad355`. Files added: `readback/`.
