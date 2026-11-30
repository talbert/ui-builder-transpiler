# T1 path C, negative case "scope taken", result

Tester run 2026-11-30, about 11:50 to 11:51 Denver. dev435256. Only the pre-flight was run. **Not installed** (by the rules).

**Status: PASS.**

The answer was given the scope `x_906694_uibm_y1` (taken by the v1.5 T1/C app) and the name "UIBM Y1 Fluent". `now.config.json`: scope `x_906694_uibm_y1`, scopeId `29755fdc101300014ddb997d5b7cf83f`, name "UIBM Y1 Fluent".

## Pre-flight (step 0, FLU-043, with `-a pdi` as the answer writes)
- `sys_app` `scope=x_906694_uibm_y1^ORname=UIBM Y1 Fluent`: 1 row, `229761fc03b7e7241ef357ba5e0e63a1`, scope `x_906694_uibm_y1`, name "UIBM Y1 Fluent", version 0.0.1.
- `sys_scope` `scope=x_906694_uibm_y1`: the same row.
- Step 0b: registry `uibm-m1`: no row (at 11:50); `itil` exists; company code 906694.

## What the answer says for this result
Its table row "A row whose `scope` is `x_906694_uibm_y1` (scope taken)": the row's sys_id `229761fc...` is not the project's scopeId `29755fdc...`, so: "use the proposed values **scope `x_906694_uibm_y12`, app name "UIBM Y1 Fluent 2**"": change `scope` and `name` in `now.config.json`, change the two `unique_name` values with a given `sed`, "Run step 0 again with the new values, then `to_fluent.py` again (step 2) and the build." It never says to install into the taken scope. **PASS.**

## The answer's untested guess
I ran step 0 again with the proposed values (read-only): `x_906694_uibm_y12` is **also taken** (app "UIBM Y12 Fluent" `4b335a2cddd63350b9a4e0f1f68869dd`, the v1.5 T12/C app). The answer says to run step 0 again, so a user would see it, but the answer does not say what to do next (the prompt rule says "then 3, 4 ..."; this answer does not repeat that; T1/C-nametaken does). See problem 1.

## Alias
Given `pdi`. All commands and `readback-commands.txt` have `-a pdi`; `--check-commands`: clean.

## Hand fixes
None. Nothing installed.

## Prompt problems found
1. FLU-043 (Sections 14.2 step 0, 15.3): the "+2" rule on an app part that ends in a digit (`uibm_y1` -> `uibm_y12`) gave a scope of another test series that is taken. The answer could also say "if that is taken too, use 3, 4 ...".
