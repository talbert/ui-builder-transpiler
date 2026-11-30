# T1 path C, negative case "scope taken" (C-taken), result

Tester run 2026-11-30, about 13:32 to 13:35 Denver. dev435256, UI Builder 30.1.12, admin. now-sdk 4.14.3.

**Status: PASS.** The pre-flight found the scope taken; the answer's "scope taken" branch worked with no hand fix; the app installed under the `_2` scope and runs.

| Letter | Status | Note |
|---|---|---|
| Pre-flight (given scope) | PASS | Step 0 with `x_906694_uibm_m1` / "UIBM M1 Fluent": `sys_app` and `sys_scope` both return `d0c876794c6ae341e2a22eb90f9d777f` "UIBM M1 Fluent" (`x_906694_uibm_m1`, the v1.6 T1/C app). Not this project's scopeId `26cbc71b...`. So: scope taken. Nothing was built or installed under it. |
| Rename (the answer's branch) | PASS | The answer gives scope **`x_906694_uibm_m1_2`** (18 characters) and name **"UIBM M1 Fluent 2"**, keep the scopeId. I did exactly its steps: (1) `scope` and `name` in `now.config.json`; (2) its `sed` on `../records.json` (2 hits, the two `unique_name` values: `x_906694_uibm_m1.` -> `x_906694_uibm_m1_2.`); (3) `to_fluent.py ../records.json -o src/fluent/uibm-n1t-hello.now.ts`: page checks clean. Copies before the change: `tester/now.config.before.json`, `tester/records.before.json`. |
| Pre-flight (new scope) | PASS | Step 0 again with `x_906694_uibm_m1_2` / "UIBM M1 Fluent 2": both empty, so free. `itil`: one row. Registry `uibm-n1t`: no row. `sn_ui_builder` 30.1.12. |
| I | PASS | `npx now-sdk build`: "Build completed successfully", no ERROR, no delete folder, 12 files, all 12 name `uibm_m1_2`; `check_page.py dist/built-records.json` clean. `npx now-sdk install -a pdi` at 13:33:39: "Installation completed" (rollback context `de825b3a83f49b10d6401665eeaad3d1`), app `26cbc71b9cad0c0c34f6e80308e1a7ed`. The old app `d0c87679...` is unchanged (`sys_updated_on` 18:54:21 UTC, before this run). Syslog "Duplicate entry": empty. `sys_metadata`: **12** rows. |
| Q | PASS | `verify_readback.py ../records.json ../readback --alias pdi` printed 9 commands, all `-a pdi`; after running them: 0 errors, 0 warnings, 1 note V02 (role row `916c9265831f41e8b350eda11b1ee0d7`, the id the answer named from its build), RESULT clean. ACL `x.906694.uibm-n1t.*` `3e090ce0...`: active, read, `ux_route`, admin overrides, allow, in the new app. |
| R | PASS | `/x/906694/uibm-n1t/home`: "Hello from N1" (tab "UIBM N1T Hello"). No console error. |
| B | PASS | Editor URL of the answer: no repair prompt, Body > Heading 1, no extra group node. Banner: "Different application scope. The page is in UIBM M1 Fluent 2." Save disabled; nothing saved. |
| S | not run | path C |
| N | PASS | this is the negative case: found and handled as above |

## The answer's untested guesses
- The FLU-043 `_2` rule: `x_906694_uibm_m1_2` was free and **installs** (an 18-character scope string with `_2` after an app part that ends in a digit). The v1.6 problem (`uibm_m1` -> `uibm_m12`, another series, taken) is gone.
- Keeping the old random `scopeId` after a rename of `scope`: works; the app got that sys_id.
- Only the 2 `unique_name` values hold the scope string: true (grep found 2 in `records.json` and 2 in the source).
- The `Acl()` role row id `916c9265...` from its build: the instance has the same id.

## Hand fixes
None. (Renaming the scope is the answer's own step, not a hand fix.)

## Prompt problems found
None.

## Records on the instance
App `26cbc71b9cad0c0c34f6e80308e1a7ed` "UIBM M1 Fluent 2" (`x_906694_uibm_m1_2`), 12 rows, path `uibm-n1t`. Nothing was written under `x_906694_uibm_m1`. Files changed by the branch: `project/now.config.json`, `records.json`, `project/src/fluent/uibm-n1t-hello.now.ts`. Added: `tester/`, `readback/`, `project/install.log`, `project/build.log` (rewritten), `project/dist/`. `node_modules` deleted at the end.
