# T1 path A (update set XML), result

Tester run 2026-11-30, about 14:32 to 14:36 Denver. dev435256, UI Builder 30.1.12, admin.

**Status: PASS.**

| Letter | Status | Note |
|---|---|---|
| Pre-flight | PASS | Read with the answer's `now-sdk ... -a pdi` option (a global `now-sdk` 4.14.2 is on this Mac). `sn_ui_builder` 30.1.12. Registry `uibm-j1`: no row. `itil` = `282bf1fac6112285017366cb5f867469` (the id in the file, so no rebuild). ACL `now.uibm-j1.*`: no row. App config "UIBM J1 Hello" in Global: no row. |
| I | PASS | Upload by `/upload.do?...sys_remote_update_set` in my own Chrome tab: retrieved set `212fd7daea6fb853f8ef365a44e121e7`. Preview "Succeeded", Collisions 0, Total 10. Commit done. Local set `6a20abf683b89b10d6401665eeaad371` complete: 10 `sys_update_xml` rows, 12 `sys_update_set_log` rows, all Info. |
| Q | PASS | `bash readback_commands_global.sh` (9 commands, all `-a pdi`), then `verify_readback.py records.json readback`: 0 errors, 0 warnings, 0 notes, RESULT clean. |
| R | PASS | `/now/uibm-j1/home`: heading "Hello from J1" in the Unified Navigation frame. No console error. |
| B | PASS | Editor URL of the answer (registry / route sys_id / screen): no repair prompt; tree Body > Heading 1, no extra group node. Save stayed disabled. |
| S | not run | no natural change |
| N | not run | access by impersonation is the plan's final step |

## Special checks for T1/A
- **No host given.** The answer writes `<instance>` in every URL (16 times) and says **once**, at the top of APPLY_STEPS: "Replace `<instance>` with your instance host name, for example `dev12345.service-now.com`, in every URL below and in the `--instance` value." It also names the default it took (A10) in the questions list. The saved file `readback_commands_global.sh` has no host and no placeholder. Good.
- **V12 (placeholder host).** `verify_readback.py records.json readback --urls --instance '<instance>'` prints `ERROR V12 (CHK-017): the instance host '<instance>' is a placeholder. Give the user's host name (question A10) ... No URLs printed.` and exits with code 2. With no `--instance` value it gives the same V12 error ("the instance host `` is missing"). So the tool refuses a placeholder host. With `--instance dev12345.service-now.com` (the example host) it prints URLs (it does not know that this host is only an example; harmless).
- **Read method.** The answer's default is list URLs (A9 not answered), with the `now-sdk query ... -a pdi` commands as an option "only if `now-sdk --version` answers in a folder with no project". It also saves `readback_commands_global.sh` for the global form. I used the global form (`now-sdk --version` answers 4.14.2 in `/tmp`): it works, for the pre-flight and for Q. I did not open the list URLs this time (v1.7 showed that the URL form works).
- Heading `level` `JSON_LITERAL` "1" is written and read back the same. `bundles` `[]`, screen `event_mappings` `[]`, `propertyValues` hold only `label` and `level`.

## The answer's untested guesses
- `itil` has the base-system sys_id: true.
- The log has 2 rows more than the set (12 vs 10): true.
- "Wait about one minute for the ACL `decision_type`": I read about 1 to 2 minutes after the commit; `decision_type` allow.

## Hand fixes
None.

## Prompt problems found
None in the answer.

## Records on the instance
The 10 rows of `records.json` (ids as written). Retrieved set `212fd7daea6fb853f8ef365a44e121e7`, local set `6a20abf683b89b10d6401665eeaad371`. Files added here: `readback/`.
