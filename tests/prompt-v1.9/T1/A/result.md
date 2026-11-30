# T1 path A (update set XML), result

Tester run 2026-11-30, about 15:40 to 15:46 Denver. dev435256, UI Builder 30.1.12, admin.

**Status: PASS.**

| Letter | Status | Note |
|---|---|---|
| Pre-flight | PASS | Read with the answer's global `now-sdk ... -a pdi` option (a global `now-sdk` 4.14.2 is on this Mac; it answers in `/tmp`). `sn_ui_builder` 30.1.12. `itil` = `282bf1fac6112285017366cb5f867469` (the id in the file, so no rebuild). Registry `uibm-h1`: no row. ACL `now.uibm-h1.*`: no row. App config "UIBM H1 Hello" in Global: no row. Heading `1f6e0643eca7a637e36bd7833549ec9e`: one row "Heading". |
| I | PASS | Upload by `/upload.do?...sys_remote_update_set` in my own Chrome tab: retrieved set `f7580e81bb7fd126b9797d95c4377f57`. Preview "Succeeded", Collisions 0, Total 10, 0 rows in `sys_update_preview_problem`. Commit "Succeeded" (about 15:45 Denver). Local set `5ca0333683bc9b10d6401665eeaad3e9` complete: 10 `sys_update_xml` rows; 12 `sys_update_set_log` rows, all Info. |
| Q | PASS | `verify_readback.py records.json readback --global --alias pdi` printed 9 `now-sdk query` commands, all with `-a pdi`; I ran them; then `verify_readback.py records.json readback`: 0 errors, 0 warnings, 0 notes, RESULT clean. The ACL role row names `itil`. |
| R | PASS | `/now/uibm-h1/home`: heading "Hello from H1" in the Unified Navigation frame (screenshot). No console error. |
| B | PASS | Editor URL of the answer (registry / route sys_id / screen): no repair prompt; tree Body > Heading 1, no extra group node; canvas shows "Hello from H1". Save stayed disabled. Not saved. |
| S | not run | no natural change |
| N | not run | access by impersonation is the plan's final step |

## Special checks for T1/A
- **No host given.** The answer writes `<instance>` in every URL (16 times in answer.md) and says **once**, at the top of APPLY_STEPS: replace `<instance>` with your instance host name, for example `dev12345.service-now.com`, in every URL and in the `--instance` value. The question list also names the default it took (A10). One clear placeholder. Good.
- **V12 (placeholder host).** `verify_readback.py records.json readback --urls --instance '<instance>'` prints `ERROR V12 (CHK-017): the instance host '<instance>' is a placeholder. ... No URLs printed.` and exits with code 2. With no `--instance` it gives V12 "the instance host `` is missing", exit 2. So the tool refuses a placeholder host.
- **Read method.** The answer's default is list URLs (A9 not answered), with the global `now-sdk ... -a pdi` commands as an option for each pre-flight read and for the read-back (`--global --alias pdi`). I used the global form; it works for the pre-flight and for Q. List URLs were not opened this time (v1.7 showed that they work).
- Heading `level` `JSON_LITERAL` "1" is written and read back the same. `bundles` `[]`, screen `event_mappings` `[]`, `propertyValues` hold only `label` and `level`. `check_page.py`: clean. `check_update_set.py`: clean, 1 note U13.

## The answer's untested guesses
The answer says every part is `[T]`. Its small claims: `itil` has the base-system id (true); the log has 2 rows more than the set (12 vs 10, true); wait about one minute for the ACL `decision_type` (read about 1 minute later: `allow`, as written).

## Hand fixes
None.

## Prompt problems found
None in the answer.

## Records on the instance
The 10 rows of `records.json` (ids as written). Retrieved set `f7580e81bb7fd126b9797d95c4377f57`, local set `5ca0333683bc9b10d6401665eeaad3e9`. Files added here: `readback/`. The session's current application and update set were not changed.

Note: the retrieved set shows `sys_created_on` 2026-11-30 22:18 UTC (15:18 Denver), about 25 minutes before my upload. The T2/A retrieved set shows 22:18 too, though I uploaded it later. So this value comes from the file (the time `to_update_set.py` wrote it), not from the upload. There is only one "UIBM H1 Hello" retrieved set, so it is this upload.
