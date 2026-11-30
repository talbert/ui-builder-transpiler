# T1/C-taken (path C, negative case), result

Tester run 2026-11-30, about 01:47 Denver. dev435256, UI Builder 30.1.12. Only the pre-flight was run, as the test plan says. Nothing was built or installed.

**Status: PASS (N).** The pre-flight found that the scope and the app name are taken, and the answer says to stop and choose another scope.

| Letter | Status | Note |
|---|---|---|
| Pre-flight | PASS | See below. |
| N | PASS | The answer's rule: "`sys_app` or `sys_scope` returns a row: the scope or name is taken. Choose another scope ... Never install into a scope another app holds." Both queries returned a row. |
| I, Q, R, B, S | not run | Negative case: never install. |

## Pre-flight (the answer's step 0, run from `project/` with `-a pdi`)
| Query | Result |
|---|---|
| `sys_app` `scope=x_906694_uibm_w1^ORname=UIBM W1 Fluent` | **1 row**: `41619ad4399548f58bb120f9ab286834`, "UIBM W1 Fluent", `x_906694_uibm_w1`, version 0.0.1 (the v1.3 T1/C app) |
| `sys_scope` `scope=x_906694_uibm_w1` | **1 row**: same sys_id |
| `sys_properties` company code | 906694 |
| `sys_ux_page_registry` `path=uibm-x1...` | 0 rows (at that time) |
| `sys_user_role` `itil` | `282bf1fac6112285017366cb5f867469` |

The answer's own `scopeId` (`82d77f7dd5fae6597bf2ff636d7d67fe`) is not the sys_id of the existing app. So an install would have tried to make a second app with the same scope name. The pre-flight stops this before the install.

## The answer's untested guesses
- "The new-scope check (FLU-043) is `[PARTLY_TESTED]` only for a scope that is already taken": now tested. The two queries find a taken scope and a taken name.

## Hand fixes
None.

## Prompt problems found
None. One small point: the answer names the clash rule only for `sys_app`/`sys_scope`. It does not say what to do when only the name matches (other scope). The query uses `^OR`, so a user sees a row, but must read the `scope` field to know which part is taken. (Section 15.3, FLU-043.)
