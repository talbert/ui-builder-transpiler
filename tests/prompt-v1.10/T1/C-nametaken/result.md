# T1 path C, negative case "only the name taken", result

Tester run 2026-12-24, 23:17 Denver. dev435256, admin. Pre-flight only (read-only), `-a pdi` in every command. Nothing installed, as the plan says.

**Status: PASS.**

## Step 2: scope and name
- `sys_app` `scope=x_906694_uibm_k1n^ORname=UIBM H1 Fluent`: one row, `947cf799457a8111adf73873e4c93717` "UIBM H1 Fluent", scope `x_906694_uibm_h1` (another scope).
- `sys_scope` `scope=x_906694_uibm_k1n`: no row.
- So only the name is taken. This is the answer's Case B: keep the scope `x_906694_uibm_k1n`, use the name "UIBM H1 Fluent 2".

## The new name, checked again (read-only)
- `scope=x_906694_uibm_k1n^ORname=UIBM H1 Fluent 2`: no row at 23:17. So the first new name was free at that time.
- My T1/C-taken run installed an app with that name at 23:19. From then on the answer's next step applies: "UIBM H1 Fluent 3" (also no row at 23:17).

## Step 3 (read-only)
Path `uibm-k1n`: no row. ACL `x.906694.uibm-k1n.*`: no row. Role `itil`: one row.

I, Q, R, B, S, N: not run.

## The answer's untested guesses
The shortened scope `x_906694_uib_k1n_2` of Case A: not tested, because that case did not apply. The answer says itself that no test has installed a shortened scope.

## Hand fixes
None. I did not run the `sed` of Case B, so `now.config.json` is as delivered.

## Prompt problems found
None.

## Records on the instance
None. `package-lock.json` was added by `npm install`; `node_modules` removed.
