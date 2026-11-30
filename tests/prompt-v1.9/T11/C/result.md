# T11 path C (second wave on T2/C), result

Tester run 2026-11-30, about 15:59 to 16:05 Denver. dev435256, UI Builder 30.1.12, admin. now-sdk 4.14.3; every command with `-a pdi` (the answer's commands have it). Applied on top of T2/C (installed about 15:55; never saved in UI Builder).

**Status: PASS.**

| Letter | Status | Note |
|---|---|---|
| Pre-flight | PASS | Step 2 as the answer says: copied `scopeId` `4e01f4b3ba9f39a08a24e71f32d1341b` from `T2/C/project/now.config.json` and `src/fluent/generated/keys.ts` from the T2/C project (this is the answer's own step, not a hand fix: the answer cannot have the user's installed copy). No step 0, no `new-scope-id` (FLU-041!). `sys_app` `x_906694_uibm_h2`: one row, `sys_id` = the `scopeId`, so it is our app. `sys_metadata` before: 14. Step 5 (transform): not needed, I know the page was not saved (`sys_update_xml` for the page: none). |
| I | PASS | Build: no ERROR; 15 files (answer: 15); no delete folder; `check_page.py` on the build: clean. `keys.ts` after the build: exactly one new entry `014832c80473af8e1f7bfaa2a99f4d26` (`sys_ux_client_script`), as the answer said. `npx now-sdk install -a pdi`: "Installation completed" about 16:01 Denver; rollback context `b7347bb683fc9b10d6401665eeaad34c`. syslog "Duplicate entry": none. `sys_metadata` after: 15. ACL role rows on the route ACL: one (`365c4539...`, the same row as T2, role `itil`). |
| Q | PASS | `verify_readback.py records.json readback/ --alias pdi`, ran the commands, tool again: 0 errors, 0 warnings, 1 note V02 (expected). **Other T2 rows unchanged:** I read all T2/C rows again with the T2 `records.json`: only the page row differs, in `composition`, `layout` and `required_translations` (3 V07, all expected). The record lists differ only by the new script row. |
| R | PASS | `/x/906694/uibm-h2/home`: 0, "+", "−", "Reset". "+" three times: 3. Reset: 0. "−": -1. Reset: 0. No console error. |
| B | PASS | Editor URL: no repair prompt; tree Heading 1, Button 1, Button 2, Button 3, no group node. Button 3 > Events: "Button clicked" > "Execute - Client script: UIBM H2 Counter Reset". Banner "Different application scope. The page is in UIBM H2 Fluent." Not saved. |
| S | not run | path C |
| N | not run | access unchanged; impersonation is the plan's final step |

## Shape checks
New Button `button_3`: `propertyValues` only `label` (like the T2/C buttons, H.3 defaults). The new script has only a comment block before `function handler` (allowed by SCR-025!: no top-level code); it runs.

## The answer's untested guesses
- `[UNTESTED]` in the answer: what an install does with the old `sys_module` and ACL role rows when the build runs **without** the T2 `keys.ts`. Not tested here, because the T2 `keys.ts` was there and was copied as the answer says. With it, the install kept the same role row (count 15, one role row).

## Hand fixes
None.

## Prompt problems found
None. (Note for the plan: the answer's step 2 depends on the tester having the installed T2 folder. Here it was in `T2/C/project/`.)

## Records on the instance
App `4e01f4b3ba9f39a08a24e71f32d1341b`: page `0c968aedfd1a45ea9763e98649e97ac2` changed, new script `014832c80473af8e1f7bfaa2a99f4d26`; 15 rows. Files changed here by the answer's step 2: `project/now.config.json` (`scopeId`), `project/src/fluent/generated/keys.ts` (copied, then the build added one entry). Added: `project/build.log`, `project/install.log`, `project/dist/`, `project/readback/`.
