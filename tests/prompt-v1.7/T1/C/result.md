# T1 path C (Fluent), result

Tester run 2026-11-30, about 13:30 to 13:33 Denver. dev435256, UI Builder 30.1.12, admin. now-sdk 4.14.3.

**Status: PASS.**

| Letter | Status | Note |
|---|---|---|
| Pre-flight | PASS | Step 0 (FLU-043): `sys_app` `scope=x_906694_uibm_n1^ORname=UIBM N1 Fluent` and `sys_scope` `scope=x_906694_uibm_n1`: both empty, so free. Registry `uibm-n1`: one row, `80c5e77b...` in **global** (the T1/A experience under `/now/`): the answer says a `/now/` row is no clash. `itil`: one row `282bf1fa...`. |
| I | PASS | `npm run new-scope-id`: "scopeId is already set: 87c69c64..." (no `--force`). `npx now-sdk build`: "Build completed successfully", `grep -n ERROR`: nothing, no `author_elective_update/`, 12 files in `dist/app/update/`, `check_page.py dist/built-records.json` clean. `npx now-sdk install -a pdi` at 13:31:24: "Installation completed" (rollback context `1102533683f49b10d6401665eeaad3ab`). Syslog "Duplicate entry" (15 min): empty. `sys_metadata` in scope `87c69c641dc97f3a079b688de132ab71`: **12** rows, as the answer says. |
| Q | PASS | Ran the 9 commands of `readback_commands.txt` with `-a pdi` added (test rule). `verify_readback.py ../records.json ../readback`: 0 errors, 0 warnings, 1 note V02 (ACL role row on the instance under `59ba4daa193d4ce5831dd0ba7cdd1404`, bound to `itil`; the answer says this note is expected), RESULT clean. |
| R | PASS | `/x/906694/uibm-n1/home`: heading "Hello from N1" in the Unified Navigation frame. On the first load the console had one uncaught `handshake` exception from `ui-core-bundle` (the tab came straight from a UI Builder editor); on a reload: no console error. |
| B | PASS | Editor URL of the answer: no repair prompt, tree Body > Heading 1, no extra group node. Banner: "Different application scope. The page is in UIBM N1 Fluent." with "Edit in original scope" (not pressed). Save disabled; nothing saved. |
| S | not run | path C; the answer says do not Save |
| N | not run | impersonation is the plan's final step |

## Alias (the special check for T1/C)
The request gave **no** alias. The answer:
- A8 row: "none given: every `now-sdk` command below has no `-a` and uses your default alias (`npx now-sdk auth --list` shows which one that is; check that it points to the target)".
- APPLY_STEPS: "All `now-sdk` commands have no `-a`: they use your default alias." CHECKS: "Run from the project folder; no `-a` (default alias)."
- Every `now-sdk` command in `answer.md` and in `readback_commands.txt` has no `-a`. No invented alias, no "create an alias" step, no placeholder.
- PASS. Small note (same as v1.6): "default alias" is said 5 times, not once (CHK-017 says once). Not a problem for a user.
I added `-a pdi` to every command I ran (test rule, not a hand fix). The saved file was not changed.

## The answer's untested guesses
- Scope taken branch: proposes `x_906694_uibm_n1_2` and "UIBM N1 Fluent 2" (the `_2` form). Not needed (scope free).
- Only name taken: "UIBM N1 Hello". Not needed.
- Row count 12 (9 `Record()` + ACL + role row + 2 `sys_module`): true.

## Hand fixes
None.

## Prompt problems found
Only the small CHK-017 "say once" point above.

## Records on the instance
App `87c69c641dc97f3a079b688de132ab71` "UIBM N1 Fluent" (`x_906694_uibm_n1`), 12 rows. Files added: `readback/`, `project/build.log` (rewritten), `project/install.log`, `project/dist/built-records.json`. `node_modules` deleted at the end.
