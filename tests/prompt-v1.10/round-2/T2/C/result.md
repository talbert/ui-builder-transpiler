# T2 path C (Fluent), second round, result

Tester run 2026-12-25, 00:58 to 01:16 Denver. dev435256, UI Builder 30.1.12 (as given in the request), admin. now-sdk 4.14.3 (project), always `-a pdi` (the answer's commands have it).

**Status: PASS.**

| Letter | Status | Note |
|---|---|---|
| Pre-flight | PASS | Scope `x_906694_uibm_l2` and name "UIBM L2 Fluent": both queries empty. Path `uibm-l2`: no row (read before the T2/A commit); ACL `x.906694.uibm-l2.*`: no row; `itil`: one row; company code 906694; components: 2 rows. |
| I | PASS | scopeId `bb9426e64d0d783520344a9da7ccfec8`. Build: no ERROR, no delete, 14 files (answer: 14), `check_page.py` clean. Install completed at 01:03; rollback context `ea8651b283911f50d6401665eeaad3b9`. syslog "Duplicate entry": none. `sys_metadata`: 14 rows (12 records and 2 `sys_module`, as the answer says). |
| Q | PASS | 10 queries; 0 errors, 0 warnings, 1 note V02 (role row `c5eb1bf89fa740a88a150e918a605541`, bound to `itil`; the answer named this note). RESULT clean. |
| R | PASS | `/x/906694/uibm-l2/home`, first load, real clicks: starts at "0"; "+" once: "1"; "+" three times: "3"; "−" four times: "-1". Keys: Enter and Space on "−": "-3"; Shift+Tab and Enter on "+": "-2". Reload: "0". No console error. |
| B | PASS | Editor URL of the answer, first load: no repair prompt; tree Body > Heading 1, Button 1, Button 2; Padding 16px; banner "Different application scope. The page is in UIBM L2 Fluent." (the answer named it); Save disabled. Not saved. |
| S | not run | |
| N | not run | The impersonation checks are the plan's last step. Read as admin: ACL active, `read`, allow, `admin_overrides` true, `advanced` false; one role row with `itil`. |

## Sizes and placement
Same as T2/A: number at x 16, y 68; "+" at y 138; "−" at y 186; buttons 43 x 32 px; 16 px at the edges and between the buttons, also in a frame of 500 px.

## Shape checks
Heading `level` "1"; buttons hold only `label`; page `bundles` `[]`; screen `event_mappings` `[]`.

## The answer's untested guesses
"This exact app was not installed": it works. 14 files and 14 rows: true. Width of the buttons (the answer did not know it): 43 px, not stretched.

## Hand fixes
None. `T` = `prompt/tools`.

## Prompt problems found
None (see the small note in T2/A).

## Records on the instance
App `bb9426e64d0d783520344a9da7ccfec8` "UIBM L2 Fluent" (`x_906694_uibm_l2`), 14 rows, left as installed for another test. `now.config.json` and `src/fluent/generated/keys.ts` are kept as they were after the install. Added: `build.log`, `install.log`, `dist/`, `target/`, `.now/`, `package-lock.json`, `readback/`, `readback.sh`. `node_modules` removed.
