# T11 path C (Fluent, change of T2/C), result

Tester run 2026-11-30, about 12:03 to 12:07 Denver. dev435256, UI Builder 30.1.12, admin. now-sdk 4.14.3. Applied on top of T2/C (installed 11:58).

**Status: PASS.**

| Letter | Status | Note |
|---|---|---|
| Pre-flight | PASS | Step 1: `sys_app` `010e3c936617a300f7255d4965913afb`, scope `x_906694_uibm_m2`, "UIBM M2 Fluent"; `sys_metadata` 14 rows (as expected). Step 2 (drift check against `target.json`, FLU-011): 10 commands with `-a pdi`, then the tool: 0 errors, 0 warnings, 1 note (V02 role by name), clean. No FLU-043 step 0: right, this is an existing app checked by its sys_id. |
| I | PASS | `npm install`, `npx now-sdk build`: success, no ERROR, no `author_elective_update/`, 15 files, `check_page.py` clean. `npx now-sdk install -a pdi` at 12:04: "Installation completed" (rollback `4d0ef23e83f09b10d6401665eeaad338`). syslog "Duplicate entry": none. `sys_metadata`: 15 rows (14 + 1), as the answer says. |
| Q | PASS | `verify_readback.py ../records.json ../readback --alias pdi` (10 commands): 0 errors, 0 warnings, 1 note (V02), clean. **Other T2 rows unchanged:** the 10 T2/C read-back files read again after T11 and compared byte by byte with `T2/C/readback-before-T11/`: only `sys_ux_macroponent.json` changed (`composition`, `layout`, `required_translations`). `layout.default.items` ends with `button_3`. New row: client script `73c7fca1238144df9151a01d5713013c` "UIBM M2 Counter Reset click". `button_3`: `label` only. |
| R | PASS | `/x/906694/uibm-m2/home`: 0 and "+", "−", "Reset". "+" x3 = 3; Reset = 0; "−" = -1; Reset = 0. No console error. (The page was white for the first 10 s.) |
| B | PASS | Editor URL from the answer: no repair prompt; tree Heading 1, Button 1, Button 2, Button 3; no extra group node. Banner "Different application scope. The page is in UIBM M2 Fluent." with "Edit in original scope" (not pressed). Save disabled. Not saved. |
| S | not run | path C |
| N | not run | final step of the plan |

## The answer's untested guesses
- "Nobody changed the page since T2": true (step 2 clean).
- Client script with only a comment block before `handler` (SCR-025): runs.
- Default `secondary` Reset button: renders outlined.

## Hand fixes
None.

## Prompt problems found
None.

## Records on the instance
App `010e3c936617a300f7255d4965913afb`: page `859fc25ab0f44c44a774a59080f40c20` changed, new client script `73c7fca1238144df9151a01d5713013c` (15 rows). Files added: `readback-before/`, `readback/`, `project/build.log`, `project/install.log`.
