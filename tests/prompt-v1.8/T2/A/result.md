# T2 path A (update set XML), result

Tester run 2026-11-30, about 14:37 to 14:41 Denver. dev435256, UI Builder 30.1.12, admin.

**Status: PASS.**

| Letter | Status | Note |
|---|---|---|
| Pre-flight | PASS | With the answer's global `now-sdk -a pdi` form: UI Builder 30.1.12; `itil` = `282bf1fa...` (as in the file); path `uibm-j2`: no row; ACL `now.uibm-j2.*`: no row; app config "UIBM J2 Counter" in Global: no row. |
| I | PASS | Upload in my own Chrome tab: retrieved set `5dfc4aeab2058153954e1ea7dfa01fd5`. Preview "Succeeded", Collisions 0, Total 12. Commit. Local set `6c916b3683f89b10d6401665eeaad3a7` complete: 12 `sys_update_xml` rows, 14 log rows, all Info. |
| Q | PASS | `readback_commands.sh` (10 commands, all `-a pdi`), then `verify_readback.py records.json readback`: 0 errors, 0 warnings, 0 notes, RESULT clean. |
| R | PASS | `/now/uibm-j2/home`: "0"; "+" twice = 2; "−" three times = -1. Buttons stacked under the number (the answer's default). No console error. |
| B | PASS | Editor URL: no repair prompt; Body > Heading 1, Button 1, Button 2; no extra group node; client scripts "UIBM J2 Counter Add one" and one more. Save disabled. |
| S | not run | no natural change |
| N | not run | plan's final step |

## Checks for this group
- Heading `level` "1" is written. Buttons have only `label` in `propertyValues` (Appendix H.3: no `variant`; default secondary, renders outlined). `bundles` `[]`, screen `event_mappings` `[]`.
- Host given: every URL has `dev435256.service-now.com`; no placeholder. Saved files `readback_commands.sh` (all `-a pdi`) and `readback_urls.txt` (host filled): no placeholder, no invented alias.
- Read method: default list URLs (`readback_urls.txt`), option global `now-sdk`. I used the global form.

## The answer's untested guesses
- `itil` base-system id: true. Log = rows + 2: true (14 vs 12). Reload resets to 0: not checked this time (T11 later reloaded the page: 0).

## Hand fixes
None.

## Prompt problems found
None.

## Records on the instance
12 rows of `records.json`. Retrieved set `5dfc4aeab2058153954e1ea7dfa01fd5`, local set `6c916b3683f89b10d6401665eeaad3a7`. Files added: `readback/` (before T11), `readback-after-T11/` (for the T11/A Q check).
