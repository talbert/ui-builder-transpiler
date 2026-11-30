# T1 path C (Fluent), result

Tester run 2026-11-30, about 14:34 to 14:37 Denver. dev435256, UI Builder 30.1.12, SDK 4.14.3.

**Status: PASS.**

The answer has no `-a` (no alias was given). By the test rule I added `-a pdi` to every `now-sdk` command I ran (query, install). This is not a hand fix.

| Letter | Status | Note |
|---|---|---|
| Pre-flight | PASS | Step 0: `sys_app` (scope `x_906694_uibm_j1` or name "UIBM J1 Fluent") empty; `sys_scope` empty. Step 0b: UI Builder 30.1.12; company code 906694; path `uibm-j1`: one row, Global (the T1/A experience, `/now/`), which the answer says is no clash; ACL `x.906694.uibm-j1.*` empty; `itil` exists. |
| I | PASS | `npm install`, `npm run new-scope-id` (`32bbb65228a453cef295338054a93c6b`), `npx now-sdk build`: "Build completed successfully", no ERROR, no delete folder, 12 files in `dist/app/update`; `check_page.py` on the built records: clean. `npx now-sdk install -a pdi`: "Installation completed". syslog "Duplicate entry" in 15 min: none. `sys_metadata` of the scope: 12 rows (as the answer says). |
| Q | PASS | The commands of `readback-commands.txt` (with `-a pdi` added) and `verify_readback.py ../records.json ../readback`: 0 errors, 0 warnings, 1 note V02 (the ACL role row is `13e706e7...`, bound to `itil` `282bf1fa...`; expected). RESULT clean. ACL `2f5c40b0...`: active, read, `admin_overrides` true, `decision_type` allow. |
| R | PASS | `/x/906694/uibm-j1/home`: "Hello from J1" in the Next Experience frame. No console error. |
| B | PASS | Editor URL of the answer: no repair prompt; tree Body > Heading 1, no extra group node. Banner: "Different application scope. The page is in UIBM J1 Fluent." with "Edit in original scope" (not pressed). Save disabled. |
| S | not run | path C; no natural change |
| N | not run | plan's final step |

## Special check: no alias given
- Every `now-sdk` command in `answer.md` and in `readback-commands.txt` has no `-a`. No invented alias, no "create an alias" step, no placeholder.
- It tells the user that the default alias is used: in the file table (line 10), in the A8 row ("every `now-sdk` command below has no `-a`, so it uses your default alias"), and at the top of APPLY_STEPS ("All commands have no `-a`: they use your **default** `now-sdk` alias. Check first with `npx now-sdk auth --list` ... that the default alias is `dev435256`"). So it says it about 3 times, not once (CHK-017). Fewer than in v1.7 (5 times). Harmless. The advice to check the default alias with `auth --list` is good.
- `readback-commands.txt` has no `-a` (allowed for T1/C) and holds the V10 note from the tool.

## The answer's untested guesses
- 12 rows in `dist/app/update` and in `sys_metadata`: true.
- UI Builder may show "No roles found": not checked (Settings not opened).

## Hand fixes
None.

## Prompt problems found
- (Small) CHK-017 says "tell the user once"; the answer says it 3 times. Same as v1.6/v1.7, less often.

## Records on the instance
App `32bbb65228a453cef295338054a93c6b` "UIBM J1 Fluent" (`x_906694_uibm_j1`, 12 rows). Rollback context `9d80e37e83b89b10d6401665eeaad343`. Files added: `readback/`, `npm-install.log`, `project/build.log`, `project/install.log`, `project/dist/`. `node_modules` deleted at the end.
