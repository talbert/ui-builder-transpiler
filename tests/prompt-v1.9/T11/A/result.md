# T11 path A (second wave on T2/A), result

Tester run 2026-11-30, about 15:56 to 16:02 Denver. dev435256, UI Builder 30.1.12, admin. Applied on top of T2/A (committed a few minutes before; the page was opened in the editor read-only but never saved).

**Status: PASS.**

| Letter | Status | Note |
|---|---|---|
| Pre-flight | PASS | Read 1 (ENV-002!) with the answer's global `now-sdk ... -a pdi` option: newest `sys_update_xml` of `sys_ux_macroponent_95ccc7a8...` with an update set has `update_guid` `d7a9db47f2c566bcd6acae3f0d981242`, `payload_hash` `-19389657`, set `5b723b32...` (T2/A): exactly what the answer expects, so the file is used as it is. Read 2: `sn_ui_builder` 30.1.12. |
| I | PASS | Upload in my own tab: retrieved set `411e1428f459ad63377f9b5c00ec9c88`. Preview "Succeeded": Inserted 1, Updated 1, Collisions 0, Total 2, no problem. Commit "Succeeded" (about 15:58 Denver). Local set `50933b3683fc9b10d6401665eeaad304` complete: 2 `sys_update_xml` rows (the page and the new script); 4 log rows, all Info. |
| Q | PASS | `verify_readback.py records.json readback --global --alias pdi` (same as the saved `readback_global.txt`, 2 commands, `-a pdi`), then the tool: 0 errors, 0 warnings, RESULT clean. **Other T2 rows unchanged:** I read all 12 T2/A rows again (into the scratchpad) and ran `verify_readback.py` with the T2 `records.json`: the only differences are on the page row, in `composition`, `layout` and `required_translations` (3 V07, all expected). The 11 other rows read back as T2 wrote them. In `composition` the three old nodes are equal to T2's; only `button_3` is new; layout items are heading_1, button_1, button_2, button_3. Page row: `sys_created_on` kept (22:18:48 UTC, the T2 value), `sys_mod_count` 1, `update_guid_history` = `9b51c60c...:-1117960628,d7a9db47...:-19389657` (chain kept). |
| R | PASS | `/now/uibm-h2/home`: 0, "+", "−", "Reset". "+" three times: 3. Reset: 0. "−": -1. Reset: 0. No console error. |
| B | PASS | Editor URL: no repair prompt; tree Heading 1, Button 1, Button 2, Button 3; canvas shows the Reset button. Button 3 > Events: "Button clicked" > "Execute - Client script: UIBM H2 Counter Reset". Configure: label "Reset", variant Secondary, tooltip "Set the number back to 0". Not saved. |
| S | not run | no natural change |
| N | not run | access unchanged; impersonation is the plan's final step |

## Shape checks
New Button: `propertyValues` only `label` and `tooltipContent` (H.3). New client script starts with `function handler` (nothing before it, SCR-025!). The answer wrote only the 2 changed/new rows (Appendix D.5), with `--previous` and `--target-rows`.

## The answer's untested guesses
- Second import with `update_guid_history` from `--previous` (`[TEST UIBT-00e, UIBT-113]`): worked; no collision; the instance keeps the chain `new:hash,old:hash`.
- `--previous` keeps `sys_created_on` and sets `sys_mod_count` 1: true on the instance.

## Hand fixes
None.

## Prompt problems found
None.

## Records on the instance
Page `95ccc7a82b11412e8fb30ed48b0e20b4` changed; new `sys_ux_client_script` `87f35ac167e24784a55889e59155313b`. Retrieved set `411e1428f459ad63377f9b5c00ec9c88`, local set `50933b3683fc9b10d6401665eeaad304`. Files added: `readback/`.

Note: my Chrome tab group was closed by someone else in the middle of this run (between Preview and Commit). I made a new tab and went on; the Preview had already finished.
