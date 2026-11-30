# T11 path A (change of the T2/A page), result

Tester run 2026-11-30, about 10:21 to 10:27 Denver, on top of T2/A. dev435256, UI Builder 30.1.12, admin.

**Status: PASS.**

| Letter | Status | Note |
|---|---|---|
| Pre-flight | PASS | Step 2 (required): newest `sys_update_xml` of `sys_ux_macroponent_5abec531...` in a set = `0288b5789a3888e8138cb2cdd8d99c89` / `-2103625149` in local set `9b16eefe...` (the T2/A commit). This is the pair the answer expects, so the file is ready. |
| I | PASS | Upload; retrieved set "UIBM Y2 Counter Reset button" `5859ac0cc37153c5fc6c7435af0b0abb` (Loaded 10:03 Denver, from the file or an earlier load; state "loaded"). Preview: Succeeded, Collisions 0, Total 2. Commit: "Succeeded in 1 Second". Local set `b1f6ea3683fc5b10d6401665eeaad333`: 2 `sys_update_xml` rows (page, new script `2d64a529...`); log 4 rows, 0 not Info. |
| Q | PASS | `verify_commands.txt` (2 commands, `-a pdi`) then `verify_readback.py`: 0/0/0, clean. Only-the-page check: the 10 T2/A read-back files read again after T11 (`readback-T2-rows/`) and compared byte by byte with `T2/A/readback/` from before T11: only `sys_ux_macroponent.json` differs, in `composition`, `layout`, `required_translations`. All other T2 rows are the same. `sys_metadata` times of the 12 T2 rows: only the page changed (mod count 0 -> 1, updated time from the file). `bundles` `[]`, screen `event_mappings` `[]`. `button_3` `propertyValues`: `label`, `tooltipContent` (no `variant`: default secondary, like the other two). |
| R | PASS | `/now/uibm-y2/home`: "0", "+", "−", "Reset" stacked. +3 -> 3, Reset -> 0, − -> -1, Reset -> 0. No console error. See the note on tooltips below. |
| B | PASS | No repair prompt; tree Heading 1, Button 1, Button 2, Button 3. Button 3 (selected, read-only): Variant "Secondary", Tooltip label "Set back to 0"; Events: "Button clicked" > "Execute - Client script, UIBM Y2 Counter Reset". Save stayed disabled; not saved. |
| S | not run | no natural change (the answer gives S as optional) |
| N | not run | needs impersonation |

**Note on R (tooltip, not a failure).** My first click run (no pause between clicks) gave − -> 0 after Reset. The cause is the tooltip: after a click the pointer rests on the button, and its tooltip ("Set back to 0") is drawn in the overlay (`SEISMIC-HOIST`) right over the button above it. `elementFromPoint` on the "−" button gave the tooltip span. A click that jumps there with no move hits the tooltip. With the pointer moved away for 1 s before each click, every step was right. A real user moves the pointer, so this is a test-tool effect, but stacked buttons with tooltips can catch a fast click.

## The answer's untested guesses
- P9 "nobody saved the page after T2": true; pre-flight step 2 proved it by the guid/hash pair.
- Reset looks like the other buttons (default secondary): yes.

## Hand fixes
None.

## Prompt problems found
None.

## Records on the instance
2 rows (page changed, script `2d64a529ecf534ef989b219990d4c252` new); retrieved set `5859ac0cc37153c5fc6c7435af0b0abb`; local set `b1f6ea3683fc5b10d6401665eeaad333`. Files added: `readback/`, `readback-T2-rows/`, `before/a_meta.json`, `a_after.json`.
