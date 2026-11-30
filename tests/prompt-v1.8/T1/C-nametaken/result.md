# T1 path C, negative case "only the name taken", result

Tester run 2026-11-30, about 14:37 Denver. dev435256. Pre-flight only, as the plan says. Not installed. All commands had `-a pdi`, as the answer says.

**Status: PASS.**

## Pre-flight (step 0 and the other reads)
| Read | Result |
|---|---|
| `sys_app` `scope=x_906694_uibm_j1n^ORname=UIBM N1 Fluent` | one row: `87c69c641dc97f3a079b688de132ab71` "UIBM N1 Fluent", scope `x_906694_uibm_n1` (another scope) |
| `sys_scope` `scope=x_906694_uibm_j1n` | empty |
| Path `uibm-j1` | two rows: Global `741335644e...` (T1/A, no clash) and `beaf847a...` in the T1/C app `32bbb652...` (an `x_906694_` scope: a clash by the answer's rule) |
| ACL `x.906694.uibm-j1.*` | one row `2f5c40b0...` (the T1/C ACL) |
| `itil` | one row |

So step 0 shows that **only the name is taken**, the scope is free: row 3 of the answer's table.

## What the answer says for this case
"Only a `sys_app` row with `name` "UIBM N1 Fluent" (another scope; only the name is taken): Keep the scope. Set `"name": "UIBM N1 Fluent 2"` in `now.config.json` (no record name holds the app name). Run step 0 again with the new name; if it is taken too, use "UIBM N1 Fluent 3", and so on." The same new name is also given up front in CONFIGURATION_NOTES. This is a concrete name by the FLU-043 rule and it says to check again. **PASS.**

What step 0 again would show today: "UIBM N1 Fluent 2" is now **taken** (by the T1/C-taken app `70e0d0bb...` that I installed a minute before, from the same rule). The answer's own "then 3" line covers it: "UIBM N1 Fluent 3" is free (read). So the branch still works with no hand fix, but only because the answer gives the "then 3" step.

## Not part of the pass, seen in the other reads
The path `uibm-j1` and the ACL `x.906694.uibm-j1.*` are taken by T1/C (both runs use the same path in the same company code). The answer's path rule finds this and says what to do ("choose another path ... for example `uibm-j1-hello`", change `path` and the ACL name, run `to_fluent.py` again); `uibm-j1-hello` is free. This is a clash made by the test plan, not by the answer. A real install would need that path change.

## Hand fixes
None. Nothing installed.

## Prompt problems found
None. (Test plan note: T1/C-nametaken and T1/C share the path `uibm-j1`; and the `+2` name of the two negative cases is the same "UIBM N1 Fluent 2", so the order of the runs decides whether `_2` is free.)
