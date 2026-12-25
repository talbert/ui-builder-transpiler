# T1 path C (Fluent), result

Tester run 2026-12-24, 23:09 to 23:25 Denver. dev435256, UI Builder 30.1.12, admin. now-sdk 4.14.3 (project).

**Status: PASS.** The answer's commands have no `-a` (as asked). I added `-a pdi` to every one that reaches an instance.

| Letter | Status | Note |
|---|---|---|
| Pre-flight | PASS | Scope and app name: both queries empty. `sn_ui_builder` 30.1.12; company code 906694; path `uibm-k1`: no row (read before the T1/A commit); ACL `x.906694.uibm-k1.*`: no row; role `itil`: one row. |
| I | PASS | `npm run new-scope-id`: `5d058a457315af5721bb74d9c03e0652`. Build: no ERROR; "the install deletes nothing"; 12 files (answer: 12); `check_page.py` on the build: clean. Install: "Installation completed" at 23:10; rollback context `3cbc303a831ddb50d6401665eeaad380`. syslog "Duplicate entry": none. `sys_metadata` in the scope: 12 rows. |
| Q | PASS | 9 queries of `readback.sh` (run from a copy with `-a pdi` added); then the tool: 0 errors, 0 warnings, 1 note V02 (role row under its own sys_id `007a3c2703f24baba11a8040e6daad09`, bound to `itil`; the answer named this note). RESULT clean. |
| R | PASS | `/x/906694/uibm-k1/home`: "Hello from K1" below the Unified Navigation header. No console error. |
| B | PASS | Editor URL of the answer: no repair prompt; tree Body > Heading 1; banner "Different application scope. The page is in UIBM K1 Fluent." (the answer named it); Save disabled. Not saved. |
| S | not run | |
| N | not run | The impersonation checks are the plan's final step. Read as admin: ACL active, `read`, allow, `admin_overrides` true. |

## Special checks for T1/C (no alias given)
- No command in `answer.md` has `-a`, and no alias name is invented. The defaults table says "None given".
- The answer says **once** that the commands use the default alias, with `npx now-sdk auth --list` to check it. (v1.9 said it three times: fixed.)
- `verify_readback.py` with no `--alias` writes NOTE V10 at the top of `readback.sh`.
- `package.json` has no script that reaches an instance any more (v1.9 problem 2: fixed).
- `records.json` is inside the project (v1.9 problem 3: fixed).

## The answer's untested guesses
It claims none. True: 12 files; the V02 note; the banner.

## Hand fixes
None. I ran the commands in this run folder and not in the generator's folder; `TOOLS` = `prompt/tools` (same files).

## Prompt problems found
None.

## Records on the instance
App `5d058a457315af5721bb74d9c03e0652` "UIBM K1 Fluent" (`x_906694_uibm_k1`), 12 rows. Files added: `project/build.log`, `install.log`, `dist/`, `target/`, `.now/`, `package-lock.json`, `readback/`, `readback.sh`, `src/fluent/generated/keys.ts`. `node_modules` removed.
