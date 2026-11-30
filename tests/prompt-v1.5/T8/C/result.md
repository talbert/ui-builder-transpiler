# T8 path C (Fluent), result

**Status: PASS (with R negative cases)** (I, Q, R, B pass; S not run; the negative cases of R pass.)

Tester run 2026-11-30, about 10:06 to 10:13 Denver. dev435256, UI Builder 30.1.12, SDK 4.14.3, alias `pdi`.

| Letter | Status | Note |
|---|---|---|
| I | PASS | `npm install`, `npx now-sdk build` (no ERROR), no delete folder, 36 files in `dist/app/update/`. `check_page.py --copied 2b9cb22f...`: RESULT clean (notes only, copied stock forms). `npx now-sdk install -a pdi` 10:06:08 to 10:06:15: "Installation completed". Rollback context `aa03eef6837c5b10d6401665eeaad3c6`. |
| Q | PASS | syslog "Duplicate entry": empty. `sys_metadata` in scope `7b6957a6...`: 36 rows (as the answer says). `verify_readback.py`: RESULT clean; notes: V02 (role row bound by name `itil`) and 7 x V06 (page property `order` filled with 1000 by the platform). ACL `x.906694.uibm-y8.*`: active, admin_overrides true, allow, read; role row `78e08db7...` -> `itil`. |
| R | PASS | INC0010170 "UIBM Y8 test C" in `/x/906694/uibm-y8/record/incident/ab73aafa837c5b10d6401665eeaad34c`: action bar "Save" + "UIBM Y8 Ping". Click: blue info message "Ping" at the top. Negative: INC0010172 "Other Y8 test" in the same workspace: only Save. INC0010170 in the T7/C workspace (`/x/906694/uibm-y7/...`): only Save. In Service Operations Workspace (`/now/sow/record/incident/...`): Save, Create incident task, Assign to me, Resolve; no Ping. Also INC0010171 "UIBM Y8 test A" here: one Ping button (the T8/A button does not leak in). |
| B | PASS | Editor URL of the answer opened "Record Default" in about 30 s, no repair prompt, 2 warnings. Banner: "Different application scope. The page is in UIBM Y8 Fluent." with the button "Edit in original scope". Save disabled; not pressed. |
| S | not run | Path C; banner recorded above. |
| N | PASS (as negative case of R) | Button hidden for "Other Y8 test" and in other workspaces (see R). Access by impersonation: final N step. |

## Pre-flight (read-only, `-a pdi`)
1. 30.1.12. 2. 906694. 3. `sys_app` / `sys_scope` `x_906694_uibm_y8`, "UIBM Y8 Fluent": empty. 4. path `uibm-y8`: no row. 5. `itil` one row. 6. `action_name=uibm_y8_ping`: no row. All as expected.

## The answer's untested guesses and how they came out
- Client-script button + experience restriction by Fluent `Record()` rows (assembled from tested parts): **works** (button shows only in this workspace, the click runs the browser code).
- No payload rows for a client-script action: works.
- `action_attributes` empty: works.
- `actionConfigId` page property written from ACT-024 / ID-019 fields: works (the restriction holds).
- Empty `UxListMenuConfig()` for "no list menu": not opened in this run (not part of the request's checks).
- Specificity 21 / 20 / 30 and `use_layout_items_only` false: Save stays on all incidents.

## Hand fixes
None.

## Prompt problems found
None new. (Banner difference against T7/C: see EXP-015!, FLU-032; cause still not known.)

## Records and data
App `7b6957a692462d005455b61789173d43` "UIBM Y8 Fluent" (36 rows). Registry `371ee2db94b748a6a666991f6490ea5a`, record page `2b9cb22f02214ca7be6cb022a653521c` (also the source page of T8/A), assignment `205712d5a19982dd5fe4e71ff78947e3`, action config `39b22c4aa10a96fbfde38f2f67ee4492`. Incidents INC0010170 "UIBM Y8 test C", INC0010172 "Other Y8 test" (made by the Table API as admin; only opened afterwards, not changed). Files added: `project/install.log`, `project/npm.log`, `readback/`. `node_modules` deleted at the end.
