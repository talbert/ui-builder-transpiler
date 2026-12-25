# T2 path C (Fluent), result

Tester run 2026-12-24, 23:20 to 23:29 Denver. dev435256, UI Builder 30.1.12, admin. now-sdk 4.14.3 (project), always `-a pdi` (the answer's commands have it).

**Status: PASS.**

| Letter | Status | Note |
|---|---|---|
| Pre-flight | PASS | Scope `x_906694_uibm_k2` and name "UIBM K2 Fluent": both queries empty. Path `uibm-k2`: no row (read before the T2/A commit); ACL `x.906694.uibm-k2.*`: no row; company code 906694; `itil`: one row; components: 2 rows; `sn_ui_builder` 30.1.12. |
| I | PASS | scopeId `c4fa5cb0673ffbdbadacb951b53c1fec`. Build: no ERROR, no delete, 14 files (answer: 14), `check_page.py` clean. Install completed at 23:21; rollback context `6a3fb8f2835ddb50d6401665eeaad301`. syslog "Duplicate entry": none. `sys_metadata`: 14 rows (12 records and 2 `sys_module`, as the answer says). |
| Q | PASS | 0 errors, 0 warnings, 1 note V02 (role row `a911abddf14f4b92b9040dc314fd3def`, bound to `itil`; the answer named this note). RESULT clean. |
| R | PASS | `/x/906694/uibm-k2/home`, real clicks: starts at "0"; "+" three times: "3"; "−" four times: "-1"; reload: "0". No console error. |
| B | PASS | Editor URL of the answer: no repair prompt; tree Body > Heading 1, Button 1, Button 2; banner "Different application scope. The page is in UIBM K2 Fluent." (the answer named it); Save disabled. Not saved. |
| S | not run | |
| N | not run | The impersonation checks are the plan's final step. Read as admin: ACL active, `read`, allow, `admin_overrides` true, `advanced` false. |

## Sizes and placement
Same as T2/A: no padding, and the two buttons touch.

## Shape checks
Heading `level` "1"; buttons hold only `label`; page `bundles` `[]`; screen `event_mappings` `[]`.

## The answer's untested guesses
"This exact page has not run on an instance": it works. 14 files: true.

## Hand fixes
None. I ran the commands in this run folder, with the tools in `prompt/tools` (same files).

## Prompt problems found
Cosmetic only: no default padding or gap (see T2/A).

## Records on the instance
App `c4fa5cb0673ffbdbadacb951b53c1fec` "UIBM K2 Fluent" (`x_906694_uibm_k2`), 14 rows, left as installed for T11. `now.config.json` and `src/fluent/generated/keys.ts` are kept as they were after the install. Added: `build.log`, `install.log`, `dist/`, `target/`, `.now/`, `package-lock.json`, `readback/`, `readback_commands.sh`. `node_modules` removed.
