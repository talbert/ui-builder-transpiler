# T1 path C (Fluent), second round, result

Tester run 2026-12-25, 00:57 to 01:16 Denver. dev435256, UI Builder 30.1.12 (as given in the request), admin. now-sdk 4.14.3 (project).

**Status: PASS.** The answer's commands have no `-a` (as asked). I added `-a pdi` to every one that reaches an instance.

| Letter | Status | Note |
|---|---|---|
| Pre-flight | PASS | Scope and app name: both queries empty. Path `uibm-l1`: no row (read before the T1/A commit); ACL `x.906694.uibm-l1.*`: no row; role `itil`: one row; company code 906694. |
| I | PASS | `npm run new-scope-id`: `df60c2e2c4b787ed2a9d8461f49c5d77`. Build: no ERROR; "the install deletes nothing"; 12 files (answer: 12); `check_page.py` on the build: clean. Install completed at 01:02; rollback context `1946517e83511f50d6401665eeaad351`. syslog "Duplicate entry": none. `sys_metadata`: 12 rows. `sys_app` reads back with the right scope and name. |
| Q | PASS | 9 queries of `readback.sh` (run from a copy with `-a pdi` added); then the tool: 0 errors, 0 warnings, 1 note V02 (role row under its own sys_id `4035fb98d3264ee48dc23c9b847f5006`, bound to `itil`; the answer named this note). RESULT clean. |
| R | PASS | `/x/906694/uibm-l1/home`, first load: "Hello from L1" below the Unified Navigation header. No console error. |
| B | PASS | Editor URL of the answer, first load: no repair prompt; tree Body > Heading 1; Padding 16px; banner "Different application scope. The page is in UIBM L1 Fluent." (the answer named it); Save disabled. Not saved. |
| S | not run | |
| N | not run | The impersonation checks are the plan's last step. Read as admin: ACL active, `read`, allow, `admin_overrides` true. |

## Sizes and placement
Heading at x 16, y 68 (header ends at y 52): 16 px at the left and at the top, in a window of 1070 px and in a frame of 500 px.

## Special checks for T1/C (no alias given)
- No command in `answer.md` has `-a` or `--alias`, and no alias name is invented. The notes say "none given".
- The answer says once that the commands use the default alias, with `npx now-sdk auth --list` to check it.
- `verify_readback.py` with no `--alias` writes NOTE V10 at the top of `readback.sh`.

## The answer's untested guesses
"It has not been installed on an instance": it works. 12 files and 12 rows: true.

## Hand fixes
None. `T` = `prompt/tools`.

## Prompt problems found
None.

## Records on the instance
App `df60c2e2c4b787ed2a9d8461f49c5d77` "UIBM L1 Fluent" (`x_906694_uibm_l1`), 12 rows. Files added: `project/build.log`, `install.log`, `dist/`, `target/`, `.now/`, `package-lock.json`, `readback/`, `readback.sh`, `src/fluent/generated/keys.ts`. `node_modules` removed.
