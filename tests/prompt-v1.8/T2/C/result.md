# T2 path C (Fluent), result

Tester run 2026-11-30, about 14:37 to 14:41 Denver. dev435256, UI Builder 30.1.12, SDK 4.14.3. All commands had `-a pdi`, as the answer says.

**Status: PASS.**

| Letter | Status | Note |
|---|---|---|
| Pre-flight | PASS | Step 0: `sys_app` (scope `x_906694_uibm_j2` or name "UIBM J2 Fluent") empty; `sys_scope` empty. Path `uibm-j2`: empty (read before the T2/A commit). ACL `x.906694.uibm-j2.*`: empty. `itil`: one row. |
| I | PASS | `npm run new-scope-id` (`0fc1803d08891687250a57d94679582c`), build: success, no ERROR, no delete folder, 14 files (as expected); built records clean. `npx now-sdk install -a pdi`: completed. No "Duplicate entry". `sys_metadata`: 14 rows. |
| Q | PASS | `verify_readback.py ../records.json ../readback --alias pdi` printed 10 commands with `-a pdi` (saved as `readback-commands.printed.txt`); after running them: 0 errors, 0 warnings, 1 note V02 (role row `4273f8a4...`, `itil`). RESULT clean. ACL `b8935551...` active, read, allow, `admin_overrides` true; role row names `itil`. |
| R | PASS | `/x/906694/uibm-j2/home`: "0"; "+" twice = 2; "−" three times = -1. No console error. |
| B | PASS | Editor URL: no repair prompt; Body > Heading 1, Button 1, Button 2. Banner "Different application scope. The page is in UIBM J2 Fluent." with "Edit in original scope" (not pressed). Save disabled. |
| S | not run | path C |
| N | not run | plan's final step |

## Checks for this group
- Heading `level` written; Buttons only `label` (H.3); `bundles` `[]`; screen `event_mappings` `[]`.
- FLU-043 step 0 is there, before `new-scope-id`, with the three outcomes and the `_2` values given (`x_906694_uibm_j2_2`, "UIBM J2 Fluent 2").
- No saved command file in the answer folder; every command in `answer.md` has `-a pdi`.

## The answer's untested guesses
- 14 files and 14 `sys_metadata` rows: true.
- U+2212 "−" label: renders right.

## Hand fixes
None.

## Prompt problems found
None.

## Records on the instance
App `0fc1803d08891687250a57d94679582c` "UIBM J2 Fluent" (14 rows; 15 after T11/C). Rollback context `848167f283f89b10d6401665eeaad3dc`. Files added: `readback/` (before T11), `readback-after-T11/`, `readback-commands.printed.txt`, `npm-install.log`, build and install logs. Note: after T11/C, `project/src/fluent/uibm_j2_counter.now.ts` holds the T11/C source (the T11/C answer says to copy it here). `node_modules` deleted at the end.
