# T2 path C (Fluent), result

Tester run 2026-11-30, about 13:37 to 13:39 Denver. dev435256, UI Builder 30.1.12, admin. now-sdk 4.14.3.

**Status: PASS.**

| Letter | Status | Note |
|---|---|---|
| Pre-flight | PASS | Step 0: `sys_app` `scope=x_906694_uibm_n2^ORname=UIBM N2 Fluent` and `sys_scope` `scope=x_906694_uibm_n2`: both empty. Registry `uibm-n2`: one row `484dfbc5...` in **global** (T2/A, under `/now/`): no clash, as the answer says. `itil` one row. Company code 906694. Version 30.1.12. |
| I | PASS | Build "Build completed successfully", no ERROR, no delete folder, 14 files, `check_page.py` clean. `npx now-sdk install -a pdi` at 13:38:01: "Installation completed" (rollback `8a8317be83f49b10d6401665eeaad3ae`), app `3331ec90a6af49e4d8c0d6eef94005ea`. Syslog "Duplicate entry": empty. `sys_metadata`: **14** rows, as the answer says. |
| Q | PASS | `verify_readback.py ../records.json ../readback --alias pdi`: 10 commands, all `-a pdi`; then 0 errors, 0 warnings, 1 note V02 (role row `a7ac84fe10c040e3beccfe0a260cb651`, `itil`), RESULT clean. ACL `edf93463...`: active, read, `ux_route`, admin overrides, allow. |
| R | PASS | `/x/906694/uibm-n2/home`: `0`, "+" and "−" side by side (Container row). "+" x3 = 3; "−" x1 = 2; "−" x3 more = -1 (the answer's own steps). No console error. |
| B | PASS | Editor: no repair prompt; Body > Heading 1, Container 1 > Button 1, Button 2; no extra group node. Banner (about 2 minutes after the install): "Private application scope. The page is in the UIBM N2 Fluent application scope and can't be edited." Save disabled; nothing saved. |
| S | not run | path C |
| N | not run | impersonation is the final step |

## The answer's untested guesses
- U+2212 label written as `−` by `to_fluent.py`: renders "−".
- Buttons in a Container row with `gap: 16px` and layout `3.1.0`: side by side, right.
- Count below 0: works.

## Hand fixes
None.

## Prompt problems found
None.

## Records on the instance
App `3331ec90a6af49e4d8c0d6eef94005ea` "UIBM N2 Fluent" (`x_906694_uibm_n2`), 14 rows (T11/C later changed the page). Added: `readback/`, `project/install.log`, `project/dist/built-records.json`. `node_modules` deleted at the end.
