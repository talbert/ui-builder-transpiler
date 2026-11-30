# T1 path C, negative case "scope taken", result

Tester run 2026-11-30, about 14:35 to 14:39 Denver. dev435256, UI Builder 30.1.12, SDK 4.14.3. All `now-sdk` commands had `-a pdi`, as the answer says.

**Status: PASS** (the pre-flight found the scope taken; the answer's "scope taken" branch worked with no hand fix).

| Letter | Status | Note |
|---|---|---|
| Pre-flight (step 0, first run) | PASS | `sys_app` `scope=x_906694_uibm_n1^ORname=UIBM N1 Fluent`: one row, `87c69c641dc97f3a079b688de132ab71` "UIBM N1 Fluent", scope `x_906694_uibm_n1` (the v1.7 T1/C app). `sys_scope` `scope=x_906694_uibm_n1`: the same row. So: **scope taken** (row 2 of the answer's table). |
| Rename branch | PASS | Followed exactly: `now.config.json` `scope` -> `x_906694_uibm_n1_2`, `name` -> "UIBM N1 Fluent 2"; in `../records.json` the 2 `unique_name` values `x_906694_uibm_n1.` -> `x_906694_uibm_n1_2.` (2 hits, as the answer says); `to_fluent.py ../records.json -o src/fluent/uibm_j1t_hello.now.ts` again (page checks clean). The ACL name `x.906694.uibm-j1t.*` stays. |
| Pre-flight (step 0, second run) | PASS | `sys_app` for `x_906694_uibm_n1_2` or "UIBM N1 Fluent 2": empty. `sys_scope` `x_906694_uibm_n1_2`: empty. Path `uibm-j1t`: empty. ACL `x.906694.uibm-j1t.*`: empty. So the scope is free. |
| I | PASS | `npm run new-scope-id` (`70e0d0bb304b3bce655c2880da897d09`), build: success, no ERROR, no delete folder, 12 files, built records clean, no file names the old scope. `npx now-sdk install -a pdi`: "Installation completed". No "Duplicate entry" in syslog. `sys_metadata` of the new scope: 12 rows. |
| Q | PASS | `readback-commands.txt` (9 commands, all `-a pdi`), then `verify_readback.py ../records.json ../readback`: 0 errors, 0 warnings, 1 note V02 (role row `b5b1f2aa...`, `itil`). RESULT clean. ACL `a771cfd4...` active, read, allow, `admin_overrides` true. |
| R | PASS | `/x/906694/uibm-j1t/home`: "Hello from J1" shows. |
| B | PASS | Editor URL of the answer: no repair prompt; Body > Heading 1. Banner "Different application scope. The page is in UIBM N1 Fluent 2." Save disabled. |
| N | PASS | The taken scope was found, and nothing was installed under `x_906694_uibm_n1`. The old app `87c69c64...` was not touched (`sys_updated_on` 13:31 Denver, before this run). |

## What the answer gives (FLU-043)
Scope taken: "Use scope `x_906694_uibm_n1_2` (18 characters) and app name "UIBM N1 Fluent 2" ... If `_2` is taken too: `x_906694_uibm_n1_3` and "UIBM N1 Fluent 3", and so on." This is the expected `_2` form. Only the name taken: keep the scope, name "UIBM N1 Fluent 2" (then 3, 4 ...). Both branches end with "Run step 0 again".

## The answer's untested guesses
- `x_906694_uibm_n1_2` is free and 18 characters are accepted: true (installed).
- 12 rows: true.
- The experience title "UIBM J1T Hello" and path `uibm-j1t` (taken from the test plan): free.

## Hand fixes
None. (The rename is the answer's own branch.)

## Prompt problems found
None.

## Records on the instance
App `70e0d0bb304b3bce655c2880da897d09` "UIBM N1 Fluent 2" (`x_906694_uibm_n1_2`, 12 rows). Rollback context `59e0ebfe83b89b10d6401665eeaad33d`. Nothing written under `x_906694_uibm_n1`.

## Files changed in this folder
`project/now.config.json` (scope, name, scopeId), `records.json` (2 `unique_name` values), `project/src/fluent/uibm_j1t_hello.now.ts` (rewritten by `to_fluent.py`): all by the answer's branch. Added `readback/`, `npm-install.log`, `project/build.log`, `project/install.log`, `project/dist/`. `node_modules` deleted at the end.
