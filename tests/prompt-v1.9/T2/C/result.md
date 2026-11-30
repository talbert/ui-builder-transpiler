# T2 path C (Fluent), result

Tester run 2026-11-30, about 15:54 to 15:58 Denver. dev435256, UI Builder 30.1.12, admin. now-sdk 4.14.3 (project); every command with `-a pdi` (the answer's commands have it).

**Status: PASS.**

| Letter | Status | Note |
|---|---|---|
| Pre-flight | PASS | Step 0 (FLU-043): `sys_app` scope `x_906694_uibm_h2` or name "UIBM H2 Fluent": no row; `sys_scope`: no row. Path `uibm-h2`: one row, the Global T2/A registry (`/now/`, no clash by the answer's rule). ACL `x.906694.uibm-h2.*`: no row. |
| I | PASS | `npm run new-scope-id` (scopeId `4e01f4b3ba9f39a08a24e71f32d1341b`); build: no ERROR; 14 files (answer: 14); no delete folder; `check_page.py` on the build: clean. `npx now-sdk install -a pdi`: "Installation completed" about 15:55 Denver; rollback context `3003f7b283fc9b10d6401665eeaad331`. syslog "Duplicate entry": none. `sys_metadata` in the scope: 14 rows. |
| Q | PASS | `verify_readback.py records.json .../T2/C/readback --alias pdi`, ran the commands, tool again: 0 errors, 0 warnings, 1 note V02 (role row `365c4539ff4340deb0369495e2e3f737`, bound to `itil`; the answer named this). ACL: `active` true, `admin_overrides` true, `advanced` false, `decision_type` allow. RESULT clean. |
| R | PASS | `/x/906694/uibm-h2/home`: "0", "+", "−". "+" twice: "2". "−" three times: "-1". Reload: "0". No console error. |
| B | PASS | Editor URL of the answer: no repair prompt; tree Body > Heading 1, Button 1, Button 2, no group node. Banner "Different application scope. The page is in UIBM H2 Fluent." with "Edit in original scope"; Save disabled. Not saved. |
| S | not run | path C; banner as above |
| N | not run | access by impersonation is the plan's final step |

## Shape checks
Heading `level` "1" written. Buttons: `propertyValues` hold only `label` (H.3: `variant` default `secondary`, left out). Page `bundles` `[]`; screen `event_mappings` `[]`. Step 0 (FLU-043) present with both branches (scope taken: `x_906694_uibm_h2_2`; name only: "UIBM H2 Fluent 2").

## The answer's untested guesses
None claimed. Row count 14 and the V02 note: true.

## Hand fixes
None.

## Prompt problems found
None.

## Records on the instance
App `4e01f4b3ba9f39a08a24e71f32d1341b` "UIBM H2 Fluent" (`x_906694_uibm_h2`), 14 rows. Added: `project/build.log`, `project/install.log`, `project/dist/`, `readback/`. T11/C builds on this project.
