# T1 path C, negative case "scope taken", result

Tester run 2026-11-30, about 15:49 to 15:51 Denver. dev435256, UI Builder 30.1.12, admin. now-sdk 4.14.3 (project), always with `-a pdi` (the answer's commands already have it).

**Status: PASS.** The pre-flight found the scope taken; the answer's "scope taken" branch renamed to the free `_2` scope; the install and the checks passed with no hand fix. Nothing was installed under the taken scope `x_906694_uibm_j1`.

| Letter | Status | Note |
|---|---|---|
| Pre-flight (step 0, FLU-043) | PASS | `sys_app` `scope=x_906694_uibm_j1^ORname=UIBM J1 Fluent`: one row `32bbb65228a453cef295338054a93c6b` "UIBM J1 Fluent", scope `x_906694_uibm_j1` (the v1.8 app). `sys_scope` `x_906694_uibm_j1`: the same row. So: **scope taken**. |
| Rename branch | PASS | The answer gives scope **`x_906694_uibm_j1_2`** and name **"UIBM J1 Fluent 2"** (the expected `_2` form; FLU-043). I did exactly what it says: set `scope` and `name` in `now.config.json`; changed `x_906694_uibm_j1.` to `x_906694_uibm_j1_2.` in `records.json` (2 values, the two `unique_name`s of rows 3 and 4; the answer said "no other value holds the scope string": true); left the ACL name `x.906694.uibm-h1t.*`; ran `to_fluent.py records.json -o src/fluent/uibm-h1t.now.ts` (RESULT clean). Step 0 again: `sys_app` and `sys_scope` for `x_906694_uibm_j1_2` / "UIBM J1 Fluent 2": both empty, so free. Other reads: path `uibm-h1t` free, ACL `x.906694.uibm-h1t.*` free, `itil` = `282bf1fa...`. |
| I | PASS | `npm run new-scope-id` (scopeId `8e9927f89bf565e74fb540e8012b86a1`); build: no ERROR; 12 files; no delete folder; `check_page.py` on the build: clean. `npx now-sdk install -a pdi`: "Installation completed" about 15:50 Denver; rollback context `45c1b73e83bc9b10d6401665eeaad33b`. `sys_app` reads back as "UIBM J1 Fluent 2" / `x_906694_uibm_j1_2`. syslog "Duplicate entry": none. `sys_metadata` in the scope: 12 rows. |
| Q | PASS | `verify_readback.py records.json readback --alias pdi`: 10 commands, all `-a pdi`; then the tool again: 0 errors, 0 warnings, 1 note V02 (role row under its own sys_id `2574460f2cc14ea3ad588c0e8284327d`, bound to `itil`; expected by the answer). RESULT clean. |
| R | PASS | `/x/906694/uibm-h1t/home`: heading "Hello from H1" shows. No console error. |
| B | PASS | Editor URL of the answer: no repair prompt; tree Body > Heading 1, no group node. Banner: "Different application scope. The page is in UIBM J1 Fluent 2." with "Edit in original scope" (the answer named this banner as normal). Not saved. |
| S | not run | path C |
| N | PASS | the negative case itself: the pre-flight caught the taken scope before any install. |

## The answer's untested guesses
- "No other value holds the scope string" (only the two `unique_name`s): true.
- 12 build files: true. Role row under its own sys_id (V02): true.
- The banner could say "Different application scope" or "Private application scope": it said "Different application scope" here. (T1/C, installed a few minutes before by the same SDK, showed "Private application scope". Not followed up.)

## Hand fixes
None. (The rename is the answer's own branch, done as written.)

## Prompt problems found
None.

## Records on the instance
App `8e9927f89bf565e74fb540e8012b86a1` "UIBM J1 Fluent 2" (`x_906694_uibm_j1_2`), 12 rows. The taken app `x_906694_uibm_j1` was not touched. Files changed here by the answer's branch: `project/now.config.json` (scope, name, scopeId), `project/records.json` (2 `unique_name`s), `project/src/fluent/uibm-h1t.now.ts` (rewritten by `to_fluent.py`). Added: `project/build.log`, `project/install.log`, `project/dist/`, `project/readback/`. `node_modules` removed at the end.
