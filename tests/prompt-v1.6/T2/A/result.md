# T2 path A (update set XML), result

Tester run 2026-11-30, about 11:55 to 11:59 Denver. dev435256, UI Builder 30.1.12, admin.

**Status: PASS.**

| Letter | Status | Note |
|---|---|---|
| Pre-flight | PASS | `itil` = `282bf1fac6112285017366cb5f867469` (no rebuild); no registry row with path `uibm-m2`; no Global app config "UIBM M2 Counter"; UI Builder 30.1.12. |
| I | PASS | Retrieved set "UIBM M2 Counter" `e6060e55f4b69b49eaf6476535c87879`. Preview: Inserted 12, Collisions 0, Total 12, 0 preview problems. Commit at 11:56:31: "Succeeded". Local set `8b4cf63683f09b10d6401665eeaad3be` complete; `sys_update_xml` 12 rows (as the answer says); log 14 rows, all Info. |
| Q | PASS | `verify_commands.txt` (10 commands, `-a pdi`), then `verify_readback.py`: 0 errors, 0 warnings, 0 notes, RESULT clean. ACL `e48ac561f48c47d59b4b871b5e3717d4` `now.uibm-m2.*`: active, read, allow, admin_overrides true; role row `itil`. Page: `heading_1` `label` (CONCAT of `count`) + `level` "1"; `button_1` `label` "+" only; `button_2` `label` "−" (U+2212) only; `bundles` `[]`; screen `event_mappings` `[]`. |
| R | PASS | `/now/uibm-m2/home`: 0; "+" x2 = 2; "−" x3 = -1. No console error. |
| B | PASS | Editor URL from the answer: no repair prompt; tree Body > Heading 1, Button 1, Button 2, no extra group node; client scripts "UIBM M2 Counter Add one" and the take-away script listed. Save disabled. Not saved. |
| S | not run | no natural change |
| N | not run | final step of the plan |

Button properties (Appendix H.3): only `label`. No `variant` (default secondary, renders outlined), no `tooltipContent` this time (v1.5 had one). Correct by PJ-022.

## The answer's untested guesses
- `itil` base-system sys_id: confirmed.
- "−" as U+2212: renders right.

## Hand fixes
None.

## Prompt problems found
None. The answer's checks still use `<path to prompt/tools>` in two places (text, not a saved command file, and not an alias): note only.

## Records on the instance
12 rows of `records.json` (T11/A later changed the page row). Retrieved set `e6060e55f4b69b49eaf6476535c87879`, local set `8b4cf63683f09b10d6401665eeaad3be`. Files added: `readback/`, `readback-before-T11/` (copy taken before T11/A, for the T11 Q check).
