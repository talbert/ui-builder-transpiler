# T8 path C (Fluent), result

**Status: PASS** (I, Q, R, B pass; N cases pass inside R; S not run). No hand fix.

Tester run 2026-11-30, about 11:42 to 12:00 Denver. dev435256, UI Builder 30.1.12. Every `now-sdk` command ran with `-a pdi`.

| Letter | Status | Note |
|---|---|---|
| I | PASS | `npm install`; `npx now-sdk build -a pdi`: "Build completed successfully", no ERROR, no delete folder, 36 files. `check_page.py --copied 12e9...`: RESULT clean (notes only). `npx now-sdk install -a pdi` (11:42:12 to 11:42:21): "Installation completed". Rollback context `79097a7a83709b10d6401665eeaad3f0`. No "Duplicate entry" in `syslog`. |
| Q | PASS | `sys_metadata` in scope `a9b03debebe911a7198f55e60a9afc42`: 36 rows (as the answer says). Read-back (`readback_commands.txt`, all `-a pdi`, `--check-commands` clean) then `verify_readback.py`: 0 errors, 0 warnings, 8 notes (1 x V02 role bound by name to `itil`; 7 x V06 `order` = 1000 filled on the page properties), RESULT clean. ACL `x.906694.uibm-m8.*`: active, read, allow, admin_overrides true; its role row names `itil`. |
| R | PASS | `/x/906694/uibm-m8/record/incident/a92b7eba...` ("UIBM M8 test C", INC0010179): action bar = Save, **UIBM M8 Ping**. Click: blue info message "Ping" at the top of the form. "UIBM M8 test A" (INC0010180) in the same workspace: button shows too. Lists tab: "No lists available" (empty own list menu, as the answer says). |
| B | PASS | Editor URL of the answer opened "Record Default" of "UIBM M8 Workspace" in about 40 s, no repair prompt, 2 warnings. Banner "Different application scope. The page is in UIBM M8 Fluent." with "Edit in original scope"; Save disabled. Did not Save. |
| S | not run | No natural change. Banner recorded above. |
| N | PASS (in R) | "Other M8 test" (INC0010181) in this workspace: Save only, no Ping. "UIBM M8 test C" in Service Operations Workspace (`/now/sow/record/incident/...`): bar = Save, Create incident task, Assign to me, Resolve; no "UIBM M8 Ping" text anywhere in the page (deep shadow DOM search: 0 nodes). Same incident in the UIBM M7 Fluent workspace (`/x/906694/uibm-m7/...`): Save only. Access by impersonation is for the final N step. |

## Pre-flight (step 0)
`sys_app` and `sys_scope` for `x_906694_uibm_m8` / "UIBM M8 Fluent": empty (free). Path `uibm-m8`: no row. `action_name=uibm_m8_ping`: no row. `itil` = `282bf1fac6112285017366cb5f867469`. Company code 906694. UI Builder 30.1.12.

## The answer's untested guesses and how they came out
- A Fluent `client_script` action, restricted to one workspace (own action config, link row, own `incident` layout, `actionConfigId` with a literal registry id): works (same as v1.5).
- `use_layout_items_only` = false (ACT-010, partly tested): Save still shows next to the button. Confirmed.
- An own `UxListMenuConfig()` with no categories for "no list menu" (WSP-033): Lists tab says "No lists available"; My Lists still works. Confirmed.
- Specificity 21 / 20 / 30: the button shows; no clash with the many other "UIBM ... Incident Layout" rows on `incident`.

## Hand fixes
None.

## Prompt problems found
None. (The test incidents for the negative case were made by the tester by Table API POST, as the plan allows.)

## Records on the instance
App `a9b03debebe911a7198f55e60a9afc42` "UIBM M8 Fluent" (36 rows), registry `6596fe3297e84a60a6ec0b4ec47d6d57`, record page `12e9f38662ca47be82e4994d0029c9c0` (also the source page of T8/A). Incidents made for T8: INC0010179 "UIBM M8 test C" `a92b7eba83b09b10d6401665eeaad32b`, INC0010180 "UIBM M8 test A" `8e2b7eba83b09b10d6401665eeaad37f`, INC0010181 "Other M8 test" `5a2bf6ba83b09b10d6401665eeaad3bf`. Files added: `project/build.tester.log`, `project/install.log`, `project/readback/`. `node_modules` removed at the end.
