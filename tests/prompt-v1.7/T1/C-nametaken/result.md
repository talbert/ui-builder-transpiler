# T1 path C, negative case "only the name taken" (C-nametaken), result

Tester run 2026-11-30, about 13:35 Denver. dev435256, admin. now-sdk 4.14.3. Only the pre-flight was run, as the test plan says. Nothing was built or installed.

**Status: PASS.**

| Letter | Status | Note |
|---|---|---|
| Pre-flight | PASS | `npm install` (the answer's first step; step 0 needs it). Step 0: `sys_app` `scope=x_906694_uibm_n1n^ORname=UIBM M1 Fluent` -> one row `d0c876794c6ae341e2a22eb90f9d777f` "UIBM M1 Fluent", scope `x_906694_uibm_m1` (another scope). `sys_scope` `scope=x_906694_uibm_n1n` -> empty. So **only the name is taken**: the third row of the answer's table. |
| Answer's branch | PASS | "Keep the scope. Use the name **"UIBM N1 Hello"** (your prefix and the purpose of the app); if that is taken too, "UIBM N1 Hello 2", 3 ... Change `name` in `now.config.json`. Run step 0 again with the new name, then go on." A concrete new name by the FLU-043 rule, and "run step 0 again" is said. |
| Re-check (read only) | PASS | `sys_app` `scope=x_906694_uibm_n1n^ORname=UIBM N1 Hello`: empty. The proposed name is free. (An app config "UIBM N1 Hello" exists from T1/A, but that is a `sys_ux_app_config`, not a `sys_app` name; no clash.) I did not change `now.config.json`. |
| I, Q, R, B, S | not run | the plan says never install this case |
| N | PASS | the negative case was found and handled |

Other points of the answer:
- It noticed that the given app name says "M1" while the prefix is "N1", kept the name as given, and said how to change it. Good.
- It keeps `scopeId` as the placeholder `RUN_npm_run_new-scope-id` and runs `new-scope-id` only after step 0. Fine.
- All `now-sdk` commands that reach the instance have `-a pdi` (14). No placeholder, no invented alias.
- Its "scope taken" branch proposes `x_906694_uibmn1n_2` (shorten the app part, because `x_906694_uibm_n1n_2` is 19 characters). Not tested here.

## Hand fixes
None.

## Prompt problems found
None.

## Records on the instance
None. `node_modules` (from `npm install`) deleted at the end.
