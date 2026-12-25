# T11 path A (second wave on T2/A), result

Tester run 2026-12-24, 23:31 to 23:38 Denver. dev435256, UI Builder 30.1.12, admin. Global `now-sdk` 4.14.2, every command with `-a pdi` (the answer's commands have it). Applied on top of T2/A (committed 23:23; never saved in UI Builder). There is no `request.md` in this folder; I used the T11 text of `tests/prompt-v1/PLAN.md` with K2.

**Status: PASS.**

| Letter | Status | Note |
|---|---|---|
| Pre-flight | PASS | Step 1: one `sys_update_xml` row with an update set, `update_guid` `880259b6d9f7d89c24a2d51fe9839a13` (as the answer expects), `payload_hash` -610312016, set `ebaff07a835ddb50d6401665eeaad3ba` (T2/A). Step 2: I had no editor tab open on this experience. |
| I | PASS | Retrieved set `8b1b7e28f7b4b6a98aaff665406a75f8`. Preview "Succeeded": Inserted 1, Updated 1, Deleted 0, Collisions 0, Total 2; 0 rows in `sys_update_preview_problem`. Commit "Succeeded" at 23:33. One local set `c912cdfa839ddb50d6401665eeaad3d5`, complete: 2 `sys_update_xml` rows; 4 log rows, 0 with status Error. |
| Q | PASS | The answer's saved `readback_commands.sh` ran as it is (its folder is this folder). 0 errors, 0 warnings, 0 notes, RESULT clean. |
| R | PASS | `/now/uibm-k2/home`, real clicks: starts at "0"; "+" three times: "3"; Reset: "0"; "−": "-1"; Reset: "0"; "+": "1"; new load: "0"; "−" then Reset: "0". No console error on the second load (error filter, with "−" and Reset pressed). On the first load I read only 30 of 50 messages, none an error. |
| B | PASS | Editor URL of the answer: no repair prompt; tree Body > Heading 1, Button 1, Button 2, Button 3. Button 3 > Events: "Button clicked" > "Execute - Client script", UIBM K2 Counter Reset. Save disabled. Not saved. |
| S | not run | |
| N | not run | Impersonation is the plan's final step. |

## Nothing else changed
I read the 12 T2/A rows before the import (clean against the T2 list) and after it. 11 rows are the same. The page row differs only in `composition`, `layout` and `required_translations`. The three old nodes and the three old layout items are equal; only `button_3` is new. One Global registry row has the path `uibm-k2`, and each Global counter script is there once.
The page kept `sys_created_on` (2026-12-24 22:57:09 Denver) and has `sys_mod_count` 1. `update_guid_history` is the chain `77899c6a...:-840132996,880259b6...:-610312016`.

## Sizes and placement
Reset stands below "−", about 74 x 32 px ("+" and "−" are 43 x 32). The three buttons touch, with no padding, as in T2.

## Shape checks
`button_3` holds only `label`. The changed file has 2 rows, not the whole experience.

## The answer's untested guesses
"This exact file has not run on an instance": it works. Preview with 0 problems: true, because the guid was still the T2 one.

## Hand fixes
None.

## Prompt problems found
None that blocked. The answer's step 1 query (`name=<row>^update_setISNOTEMPTY`) works and gives one clear row; the generator says that the prompt has no filled-in form of it, so this query is worth adding.

## Records on the instance
Page `e481cd0d29184027ac9cf924b27a3ba6` changed; new `sys_ux_client_script` `60017801f0464085a52452b4e02f4350`; the retrieved set and the local set named above. Files added here: `readback/`.
