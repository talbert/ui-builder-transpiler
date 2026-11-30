# T1 path C (Fluent), result

**Status: PASS** (I, Q, R, B pass; S not run, as the answer says; N not run).

Tester run 2026-11-29, about 19:28 to 19:36 Denver. dev435256, UI Builder 30.1.12, SDK 4.14.3, alias `pdi`. Done exactly as `answer.md` says, from `T1/C/project/`. No hand fix.

| Letter | Status | Note |
|---|---|---|
| I | PASS | `npm install`, `npx now-sdk build -a pdi`: "Build completed successfully", `grep ERROR` empty, no `author_elective_update` folder, 12 files in `dist/app/update/`. `xml_to_records.py` + `check_page.py`: clean. `npx now-sdk install -a pdi` (19:30:07 to 19:30:18): "Installation completed", rollback `968a9fe683701b10d6401665eeaad32e`. `syslog` "Duplicate entry" in the last 15 minutes: none. `sys_metadata` in scope `af3040d328b2ede00270b1917010fede`: 12 rows (as the answer says). |
| Q | PASS | `verify_readback.py`: 0 errors, 0 warnings, 1 note V02 (the ACL role row is `8f11239b18d74da7a9a3f0c796ac561d`, not the record list id; the answer says this is expected). ACL role row binds `itil` `282bf1fa...`. RESULT clean. |
| R | PASS | `/x/906694/uibm-v1/home` as admin: heading "Hello from V1" in the Unified Navigation frame. No console error. |
| B | PASS | Editor URL of the answer opens. No repair prompt. Tree: Body > Heading 1. |
| S | not run | Path C. Editor banner: "Different application scope. The page is in UIBM V1 Fluent." with the button "Edit in original scope" (not pressed). |
| N | not run | Final impersonation step of the plan. |

## Pre-flight (all done, all as expected)
Company code 906694; no `uibm-v1` registry row; `itil` exists (one row); version 30.1.12.

## The answer's untested guesses and how they came out
None. The answer said "Roles: No roles found" or "itil" may show in UI Builder; the Settings tab was not opened.

## Hand fixes
None.

## Prompt problems found
None. (Small: the answer says "npm install already ran"; `node_modules` was there and `npm install` ran again without change.)

## Records left on the instance
App "UIBM V1 Fluent" `af3040d328b2ede00270b1917010fede` (12 rows). Added: `readback/`, `project/install.log`, `project/built.json`, `project/build.gen.log` (the generator's build log; `build.log` is now the tester's build).
