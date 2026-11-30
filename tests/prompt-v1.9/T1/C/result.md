# T1 path C (Fluent), result

Tester run 2026-11-30, about 15:46 to 15:49 Denver. dev435256, UI Builder 30.1.12, admin. now-sdk 4.14.3 (project), always with `-a pdi`.

**Status: PASS.**

| Letter | Status | Note |
|---|---|---|
| Pre-flight | PASS | Step 0 (FLU-043): `sys_app` scope `x_906694_uibm_h1` or name "UIBM H1 Fluent": no row; `sys_scope` `x_906694_uibm_h1`: no row. Path `uibm-h1`: one row, the Global T1/A registry `cf5b4744...` (`/now/`), which the answer says is no clash. ACL `x.906694.uibm-h1.*`: no row. Company code 906694. |
| I | PASS | `npm install`, `npm run new-scope-id` (scopeId `947cf799457a8111adf73873e4c93717`), `npx now-sdk build`: no ERROR line; no `author_elective_update` folder; 12 files in `dist/app/update` (the answer said 12); `xml_to_records.py` + `check_page.py` on the build: RESULT clean. `npx now-sdk install -a pdi`: "Installation completed" about 15:47 Denver; rollback context `3731373a83bc9b10d6401665eeaad378`. syslog "Duplicate entry" in the last 15 minutes: none. `sys_metadata` in the scope: 12 rows. |
| Q | PASS | `verify_readback.py ../records.json ../readback --alias pdi` (I added the alias; the answer's form has none), ran the 10 commands, then the tool again: 0 errors, 0 warnings, 1 note V02 (the `Acl()` role row is under its own sys_id `e13baeb10f494169b825f493bd253db1`, bound to `itil` `282bf1fa...`; the answer said this). RESULT clean. |
| R | PASS | `/x/906694/uibm-h1/home`: heading "Hello from H1" in the Unified Navigation frame. No console error. |
| B | PASS | Editor URL of the answer: no repair prompt; tree Body > Heading 1, no extra group node. Banner: "Private application scope. The page is in the UIBM H1 Fluent application scope and can't be edited." Save disabled. |
| S | not run | path C; the banner above is what the editor says |
| N | not run | access by impersonation is the plan's final step |

## Special checks for T1/C (no alias given)
- Every `now-sdk` command in the answer has no `-a`. The answer invents no alias and does not ask the user to make one. It says that the commands use the default alias, and gives `npx now-sdk auth --list` to check that it points to dev435256. It says this in three places (the A8 row of the defaults table, the first lines of APPLY_STEPS, and the read-back row "no `--alias`: default alias, note V10"), not just once. Small point, not a failure: the plan asks "tell the user once"; three short repeats do no harm.
- Its question list asks "(4) Which `now-sdk` alias points to dev435256?" That is a question, not an invented alias.
- `verify_readback.py` without `--alias` prints NOTE V10 "no --alias: these commands have no -a, so now-sdk uses the default alias. Tell the user once ...". Good.
- No saved command file in the project holds an alias or a placeholder (the answer saved none; `build.log` and `install.log` are logs).
- Heading `level` "1" written; `bundles` `[]`, screen `event_mappings` `[]`, `propertyValues` only `label` and `level`. Step 0 (FLU-043) is present with the scope-taken and name-taken branches.

## The answer's untested guesses
The answer says nothing is untested. Its claims: 12 build files (true); `Acl()` makes the role row under its own sys_id (true, V02); Save disabled on a page of another application (true); the `/now/` row of the same path is no clash (true: both run).

## Hand fixes
None.

## Prompt problems found
None. (Minor: the default-alias sentence is said three times, not once.)

## Records on the instance
App `947cf799457a8111adf73873e4c93717` "UIBM H1 Fluent" (`x_906694_uibm_h1`), 12 `sys_metadata` rows. Files added: `project/build.log`, `project/install.log`, `project/dist/`, `readback/`. `node_modules` removed at the end.

Note: the run-time page header showed "Application scope: Global / Update set: Default [Global]" in red. I did not change the session's application or update set; I left it as it was.
