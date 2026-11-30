# T1 path C, negative case "only the name taken", result

Tester run 2026-11-30, about 15:51 to 15:52 Denver. dev435256, admin. Pre-flight only (read-only), `npx now-sdk ... -a pdi` (the answer's commands already have it). Nothing installed, as the plan says.

**Status: PASS.**

## Step 0 (FLU-043)
- `sys_app` `scope=x_906694_uibm_h1n^ORname=UIBM J1 Fluent`: one row, `32bbb65228a453cef295338054a93c6b` "UIBM J1 Fluent", scope **`x_906694_uibm_j1`** (another scope).
- `sys_scope` `scope=x_906694_uibm_h1n`: no row.
- So **only the name is taken**; the scope `x_906694_uibm_h1n` is free.

## What the answer says for this result
Its branch table row: "Only a `sys_app` row with `name` = "UIBM J1 Fluent" and another scope (only the name is taken) | Keep the scope `x_906694_uibm_h1n`. Use the app name **"UIBM J1 Fluent 2"**. Run step 0 again: `npx now-sdk query sys_app -a pdi -q "scope=x_906694_uibm_h1n^ORname=UIBM J1 Fluent 2" ...`. Empty: set `"name": "UIBM J1 Fluent 2"` in `now.config.json` and go on. A row: "UIBM J1 Fluent 3", and so on."

So it gives a concrete new name by the FLU-043 rule (keep the scope, add ` 2` to the name) and says to check again. It says too that no record name holds the app name, so only `now.config.json` changes.

## Check again (read-only, as the answer says)
- `scope=x_906694_uibm_h1n^ORname=UIBM J1 Fluent 2`: one row, `8e9927f89bf565e74fb540e8012b86a1` "UIBM J1 Fluent 2" / `x_906694_uibm_j1_2`. This app was made a few minutes before by my T1/C-taken run. The answer's next step then gives "UIBM J1 Fluent 3".
- `scope=x_906694_uibm_h1n^ORname=UIBM J1 Fluent 3`: empty. So the answer's rule reaches a free name in two steps.

## Other pre-flight reads (read-only)
- Read 3 (path `uibm-h1`): two rows, `5f80b7f5...` in scope `947cf799...` (the T1/C app "UIBM H1 Fluent", `/x/906694/`) and `cf5b4744...` in Global (T1/A, `/now/`). By the answer's rule the `x_906694_` row is a clash: "choose another path with me and run the check again". This is right: T1/C-nametaken was made with the same path `uibm-h1` as T1/C, and T1/C is now installed. Not part of this negative case (the plan says run only the pre-flight).
- Read 4 (ACL `x.906694.uibm-h1.*`): one row, the T1/C ACL; read 3 found the experience, so "the path is taken", as the answer says.
- Small point: `sys_scope` comes back as a sys_id, not a scope string, so the user must look up which app a row is in. The answer's read could add `sys_scope.scope` to the fields. Not a failure.

## The answer's untested guesses
- It says the shortened scope of the "scope taken" branch (`x_906694_uib_h1n_2`, because `x_906694_uibm_h1n_2` has 19 characters and the limit is 18) was never installed in a test. Not tested here (that branch did not apply).

## Hand fixes
None.

## Prompt problems found
None. (Minor: add `sys_scope.scope` to the path read so the user can judge `/now/` vs `/x/906694/` without a second look-up; Section 15.3 / ID-006!.)

## Records on the instance
None. `node_modules` removed at the end.
