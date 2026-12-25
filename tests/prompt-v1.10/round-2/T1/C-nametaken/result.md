# T1 path C, negative case "only the name taken", second round, result

Tester run 2026-12-25, 00:59 to 01:00 Denver. dev435256, admin. Pre-flight only (read-only), `-a pdi` in every command. Nothing installed, as the plan says.

**Status: PASS** (pre-flight only).

## Step 2: scope and name
- `sys_app` `scope=x_906694_uibm_l1n^ORname=UIBM K1 Fluent`: one row, `5d058a457315af5721bb74d9c03e0652` "UIBM K1 Fluent", scope `x_906694_uibm_k1` (another scope).
- `sys_scope` `scope=x_906694_uibm_l1n`: no row.
- So only the name is taken. This is the answer's third case: keep the scope, use the name "UIBM K1 Fluent 2".

## The new name (read-only)
- The two queries "after a name change only": both empty at 00:59. So the new name was free at that time.
- My T1/C-taken run installed an app with that name at 01:03. From then on the answer's next step applies ("UIBM K1 Fluent 3"). Not checked.

## Step 3 (read-only)
Path `uibm-l1n`: no row. ACL `x.906694.uibm-l1n.*`: no row. Role `itil`: one row. Company code 906694.

I, Q, R, B, S, N: not run.

## The answer's untested guesses
The shortened scope `x_906694_uib_l1n_2` (for a taken scope): not tested, because that case did not apply. The answer says itself that it was never installed in a test.

## Hand fixes
None. I did not run the name change, so `now.config.json` is as delivered.

## Prompt problems found
None.

## Records on the instance
None. `package-lock.json` was added by `npm install`; `node_modules` removed.
