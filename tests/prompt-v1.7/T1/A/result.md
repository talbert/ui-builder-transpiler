# T1 path A (update set XML), result

Tester run 2026-11-30, about 13:27 to 13:33 Denver. dev435256, UI Builder 30.1.12, admin.

**Status: PASS.**

| Letter | Status | Note |
|---|---|---|
| Pre-flight | PASS | Read in my own Chrome tab (the answer's list URLs, read as `JSONv2` of the same query). `sn_ui_builder` 30.1.12. `itil` = `282bf1fac6112285017366cb5f867469` (the base-system id the file uses, so no rebuild). Registry `uibm-n1`: no row. App config "UIBM N1 Hello" in Global: no row. ACL `now.uibm-n1.*`: no row. |
| I | PASS | Upload by `/upload.do?...sys_remote_update_set`: retrieved set `4ca674247b81daf9fd18ab7540654769`. Preview "Succeeded", Collisions 0, Total 10, 0 rows in `sys_update_preview_problem`. Commit "Succeeded in 0 Seconds". Local set `bf515b3283f49b10d6401665eeaad3f9` complete: 10 `sys_update_xml` rows, 12 `sys_update_set_log` rows, all Info (10 + start and end, as the answer says). |
| Q | PASS | See "Read method" below. `--global --alias pdi` form, run from `/tmp` (any folder): 9 commands, all `-a pdi`; `verify_readback.py`: 0 errors, 0 warnings, 0 notes, RESULT clean. |
| R | PASS | `/now/uibm-n1/home`: heading "Hello from N1" in the Unified Navigation frame. No console error. |
| B | PASS | Editor URL of the answer (registry / route sys_id / screen): no repair prompt, tree Body > Heading 1, no extra group node. Save stayed disabled; nothing saved. |
| S | not run | no natural change |
| N | not run | access by impersonation is the plan's final step |

## Read method (the special check for T1/A)
The answer takes the default "no global `now-sdk`" (A9) and gives **list URLs** for the pre-flight and `verify_readback.py --urls <instance URL>` for Q, with `--global --alias pdi` as the option when `now-sdk --version` answers.
- `--urls https://dev435256.service-now.com` printed 9 `JSONv2` URLs, each with the absolute file to save. I opened them in the browser: each gave `{"records":[...]}` with `__status` `success`. **Works.** The browser tool cuts long return values (about 1000 characters), so I could save only the 6 small files by hand (`readback-urls/`: app config, registry, screen type, route, ACL, ACL role). `verify_readback.py ... readback-urls --urls ...` read them: 0 errors; 4 warnings V08 only for the 3 tables I did not save (page property, page, screen); 6 notes V06 "FILLED `__status` = success" (a field of the `JSONv2` wrapper, not of the row). So the URL form is read right by the tool. Small tool point: `__status` should be ignored, not noted.
- `--global --alias pdi`: a global `now-sdk` 4.14.2 is on this Mac (`/opt/homebrew/bin/now-sdk`). The 9 printed `now-sdk query ... -a pdi` commands ran from `/tmp`; read-back complete; RESULT clean. **Works.** This is the Q result above.

## The answer's untested guesses
- `itil` has the base-system sys_id: true.
- No version note needed for 30.1.12: true.
- The log has 2 rows more than the set (start and end): true (12 vs 10).
- "wait about one minute for the ACL `decision_type`": I read 5 minutes after the commit; `decision_type` allow.

## Hand fixes
None.

## Prompt problems found
None in the answer. Tool note: `verify_readback.py` with `JSONv2` files gives V06 notes for `__status` (Section 14.1 read-back, `verify_readback.py`).

## Records on the instance
The 10 rows of `records.json` (ids as written). Retrieved set `4ca674247b81daf9fd18ab7540654769`, local set `bf515b3283f49b10d6401665eeaad3f9`. Files added here: `readback/` (global form), `readback-urls/` (6 `JSONv2` files).
