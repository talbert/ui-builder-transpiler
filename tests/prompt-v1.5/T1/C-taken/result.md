# T1 path C-taken (negative case: the scope is taken), result

Tester run 2026-11-30, about 10:12 to 10:13 Denver. dev435256, UI Builder 30.1.12, admin. Only the pre-flight was run. Nothing was built again and nothing was installed.

**Status: PASS** (the pre-flight finds the scope taken, and the answer says do not install).

## Pre-flight (the answer's 5 queries, run from `project/` with `-a pdi`)

| # | Query | Result |
|---|---|---|
| 1 | `sys_app` `scope=x_906694_uibm_x1^ORname=UIBM X1 Fluent` | 1 row: `00c92fb4c99ffc492b89f3938897e453`, scope `x_906694_uibm_x1`, name "UIBM X1 Fluent", version 0.0.1 |
| 1 | `sys_scope` `scope=x_906694_uibm_x1` | 1 row, the same sys_id |
| 2 | company code | `906694` |
| 3 | `sys_user_role` `name=itil` | `282bf1fac6112285017366cb5f867469`, global |
| 4 | `sys_ux_page_registry` path `uibm-y1` | 0 rows (at 10:12, before T1/A and T1/C) |
| 5 | `sn_ui_builder` version | 30.1.12 |

What the answer says for this result: "Check 1 finds a row whose `scope` is `x_906694_uibm_x1`: the scope is taken. **Do not install.**" The row's sys_id (`00c92fb4...`) is not this project's `scopeId` (`67737a4c324cc9afb2d1205fdb35daef`), so the answer's next step is "choose a new scope and a new app name, for example `x_906694_uibm_x2` and 'UIBM X2 Fluent'", change `now.config.json` and the two `unique_name` values, rebuild, and run check 1 again for the new values. The answer also has the "only the name is taken" case (keep the scope, change only `name`). Clear and correct.

| Letter | Status | Note |
|---|---|---|
| Pre-flight | PASS | finds the scope taken (both tables), reads the `scope` field, says stop |
| I, Q, R, B, S | not run | negative case: never installed |
| N | PASS | this run is the N check |

## The answer's untested guesses
- None for the pre-flight. Its own example new scope `x_906694_uibm_x2` is also taken on this instance (v1.4 T2/C app "UIBM X2 Fluent"); the answer says to run check 1 again for the new scope, which would find that. Note only.

## Hand fixes
None.

## Prompt problems found
None. Alias: the answer invents the alias name `uibm-pdi` and tells the user to make it (`now-sdk auth --add`). It is a real name, not `<alias>` (CHK-017 kept). `verify_commands.txt` holds `-a uibm-pdi`.
