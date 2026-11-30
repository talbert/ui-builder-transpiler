# T11 path C (Fluent, change of T2/C), result

Tester run 2026-11-30, about 14:42 to 14:46 Denver. dev435256, UI Builder 30.1.12, SDK 4.14.3. On top of T2/C of this rerun, in the T2/C project folder (as the answer says). All commands had `-a pdi`.

**Status: PASS.**

| Letter | Status | Note |
|---|---|---|
| Pre-flight | PASS | No FLU-043 step 0 (right: the app exists). The answer's identity check: `scopeId` `0fc1803d...` (32 hex), `src/fluent/generated/keys.ts` exists, `sys_app` `x_906694_uibm_j2` sys_id = `0fc1803d...`. Step 2 (transform) not needed: the page `e60fc2c9...` has `sys_mod_count` 0 and was not saved in UI Builder. |
| I | PASS | Copied the answer's `uibm_j2_counter.now.ts` into `T2/C/project/src/fluent/`. Build: success, no ERROR, no delete folder, 15 files (expected 15); built records clean. `npx now-sdk install -a pdi`: completed. No "Duplicate entry". `sys_metadata`: 15 rows (14 + the new script `fd6675f4fe018f9a2882b1bb7c3683eb`). |
| Q | PASS | New script: `macroponent` `e60fc2c9...`, `api.setState('count', 0);`. `verify_readback.py T11/C/records.json T11/C/readback --alias pdi` (commands run, all `-a pdi`): 0 errors, 0 warnings, 1 note V02, clean. **Other T2 rows unchanged:** all T2/C tables read again (`T2/C/readback-after-T11/`) and compared with the read-back from before T11: only the page `e60fc2c9...` changed (`composition`, `layout`, `required_translations`). |
| R | PASS | `/x/906694/uibm-j2/home`: "0", "+", "−", "Reset". "+" x3 = 3, Reset = 0, "−" = -1, Reset = 0. No console error. |
| B | PASS | Editor URL: no repair prompt; Heading 1, Button 1, Button 2, Button 3; Button 3 Events: "Button clicked" > "Execute - Client script" "UIBM J2 Counter Reset". Banner "Different application scope. The page is in UIBM J2 Fluent." Save disabled. (Selecting Button 3 once opened the label popover; I pressed Cancel. Nothing saved.) |
| S | not run | path C |
| N | not run | plan's final step |

## Checks for this group
- Heading `level` written; Buttons only `label`; `bundles` `[]`; screen `event_mappings` `[]`.
- Every command has `-a pdi`; no saved command file.
- This time the Reset is a client script (new row), not the no-code set-state of v1.7. Both work.

## The answer's untested guesses
- 15 files / 15 rows: true. No delete folder: true.
- A Fluent re-install keeps `sys_mod_count` 0 and `sys_updated_on` of the changed page (seen: `e60fc2c9...` `sys_mod_count` 0, `sys_updated_on` still the T2 install time, while `composition` changed). Known (FLU-011!).

## Hand fixes
None.

## Prompt problems found
None.

## Records on the instance
App `0fc1803d08891687250a57d94679582c` now 15 rows; new script `fd6675f4fe018f9a2882b1bb7c3683eb`. Rollback context `b64223ba83f89b10d6401665eeaad32b`. Files added: `readback/`. The project used is `T2/C/project` (its `node_modules` was deleted at the end).
