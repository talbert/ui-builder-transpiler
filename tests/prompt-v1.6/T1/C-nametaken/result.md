# T1 path C, negative case "only the name taken", result

Tester run 2026-11-30, about 11:51 Denver. dev435256. Only the pre-flight was run. **Not installed** (by the rules).

**Status: PASS.**

The answer was given the free scope `x_906694_uibm_m1n` and the taken name "UIBM Y1 Fluent". `now.config.json`: scope `x_906694_uibm_m1n`, scopeId `be3875511deb0f6575b7d38f0b18fb89`, name "UIBM Y1 Fluent".

## Pre-flight (step 0, FLU-043, `-a pdi` as written)
- `sys_app` `scope=x_906694_uibm_m1n^ORname=UIBM Y1 Fluent`: 1 row, `229761fc03b7e7241ef357ba5e0e63a1`, scope **`x_906694_uibm_y1`** (another scope), name "UIBM Y1 Fluent".
- `sys_scope` `scope=x_906694_uibm_m1n`: empty.
- So only the name is taken. The pre-flight shows it clearly (the `scope` field of the found row is another scope).
- Step 0b: registry `uibm-m1`: no row; `itil` exists.

## What the answer says for this result (exact)
Table row "Only a `sys_app` row with `name` = "UIBM Y1 Fluent" and another `scope` (only the name is taken)": "Keep the scope. Use the proposed **name "UIBM M1 UIBM Y1 Fluent"** (your prefix "UIBM M1" before the app name, as the rule says; if you prefer "UIBM Y1 Fluent 2", check that one the same way). Change only `name` in `project/now.config.json`: no record name holds the app name, so no record changes. Run step 0 again with the new name, then build."

This follows the FLU-043 rule (prefix A7 before an app name that lacks the prefix), names a concrete new name, and says to check again. Its question 5 also tells the user that the given app name does not start with the prefix. **PASS.**

I checked the proposed name (read-only): `sys_app` `name=UIBM M1 UIBM Y1 Fluent`: empty, so it would pass.

For "scope taken" it proposes `x_906694_uibm_m1n2` / "UIBM Y1 Fluent 2" and says "(`2`, then `3` ... if it is taken too)". Not needed here.

## Alias
Given `pdi`. All commands and `readback-commands.sh` (9 commands) have `-a pdi`; `--check-commands`: clean. The v1.5 problem (a `<alias>` placeholder and no saved command file) is fixed.

## Hand fixes
None. Nothing installed.

## Prompt problems found
None. (Note: the name "UIBM M1 UIBM Y1 Fluent" is correct by the rule but reads oddly; the answer offered "UIBM Y1 Fluent 2" as an option, which is fine.)
