# T1 path C-nametaken (negative case: only the app name is taken), result

Tester run 2026-11-30, about 10:13 Denver. dev435256, UI Builder 30.1.12, admin. Only the pre-flight was run. Nothing was built again and nothing was installed.

**Status: PASS** (the pre-flight shows that only the name is taken, and the answer says what to do, as FLU-043 asks).

## Pre-flight (the answer's steps 1, 2, 3, 5; run from `project/` with `-a pdi` in place of `<alias>`)

| Step | Query | Result |
|---|---|---|
| 1 | `sys_app` `scope=x_906694_uibm_y1n^ORname=UIBM X1 Fluent` | 1 row: `00c92fb4c99ffc492b89f3938897e453`, scope **`x_906694_uibm_x1`**, name "UIBM X1 Fluent" |
| 1 | `sys_scope` `scope=x_906694_uibm_y1n` | 0 rows: the scope is free |
| 2 | `sys_ux_page_registry` path `uibm-y1` | 0 rows (at 10:13) |
| 3 | `sys_user_role` `name=itil` | 1 row, `282bf1fac6112285017366cb5f867469` |
| 5 | company code | `906694` |

The `sys_app` row has another `scope` than `x_906694_uibm_y1n`, and `sys_scope` is empty. That is the answer's case (2), word for word: "Only a `sys_app` row whose `name` is 'UIBM X1 Fluent' and whose `scope` is another string ...: only the name is taken. Keep the scope `x_906694_uibm_y1n`. Change only `"name"` in `project/now.config.json` to **'UIBM Y1 Fluent'**; no experience name holds the app name, so nothing else changes. Build again and run step 1 again with the new name: both queries must now be empty. A second app with the same name was not tested, so do not install under a name that is taken."

| Letter | Status | Note |
|---|---|---|
| Pre-flight | PASS | the `^OR` query returns the row; reading `scope` shows only the name is taken; the answer names the fix and a re-check |
| I, Q, R, B, S | not run | negative case: never installed |
| N | PASS | this run is the N check |

## The answer's untested guesses
- The proposed new name "UIBM Y1 Fluent": at 10:13 it was free (`sys_app` `name=UIBM Y1 Fluent`: 0 rows). At 10:15 the T1/C run of this rerun installed an app with that same name. So the answer's example name is taken now too; its "run step 1 again with the new name" step would find this. The answer is still right, because it says to check again.

## Hand fixes
None.

## Prompt problems found
| # | Problem | Section |
|---|---|---|
| 1 | The answer writes `-a <alias>` in every command in `answer.md` and saved no `verify_commands.txt` (the tool gave warning V10, no alias). CHK-017 asks for a real alias from the facts or the default; this answer left the placeholder. (Other path C answers of this group chose a real name.) | CHK-017, 14.2 |
| 2 | FLU-043 could say: a new app name you choose must pass the same free-name check (the example name here was taken a few minutes later by another run). The answer already does this; the rule text could make it general. | FLU-043, 15.3 |
