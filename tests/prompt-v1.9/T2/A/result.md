# T2 path A (update set XML), result

Tester run 2026-11-30, about 15:52 to 15:54 Denver. dev435256, UI Builder 30.1.12, admin.

**Status: PASS.**

| Letter | Status | Note |
|---|---|---|
| Pre-flight | PASS | With the answer's global `now-sdk ... -a pdi` option (A9 not answered, so list URLs are its default; the global form is its stated option). `sn_ui_builder` 30.1.12; `itil` = `282bf1fac6112285017366cb5f867469` (no rebuild); path `uibm-h2`: no row; ACL `now.uibm-h2.*`: no row; app config "UIBM H2 Counter" in Global: no row. |
| I | PASS | Upload in my own tab: retrieved set `b591975b8484fc3890fbec6d3987499d`. Preview "Succeeded", Collisions 0, Total 12, 0 preview problems. Commit "Succeeded". Local set `5b723b3283fc9b10d6401665eeaad311` complete: 12 `sys_update_xml` rows; 14 log rows, all Info. |
| Q | PASS | `verify_readback.py records.json readback --global --alias pdi`: the commands are the same as the saved `readback_global.txt` (10 commands, all `-a pdi`); ran them; tool again: 0 errors, 0 warnings, 0 notes, RESULT clean. |
| R | PASS | `/now/uibm-h2/home`: "0", "+" and "−" buttons. "+" twice: "2". "−" three times: "-1". Reload: "0". The "−" label (U+2212) shows as a minus sign, not an escape or a box. Tooltip "Add 1" shows on hover. No console error. |
| B | PASS | Editor URL of the answer: no repair prompt; tree Body > Heading 1, Button 1, Button 2, no group node; client scripts "UIBM H2 Counter Add one" / "Take away one" listed. Save disabled. Not saved. |
| S | not run | no natural change |
| N | not run | access by impersonation is the plan's final step |

## Shape checks
- Heading `level` "1" written. Buttons: `propertyValues` hold only `label` and `tooltipContent` (Appendix H.3: "Write it: `label`, `tooltipContent`"; `variant` left out = default `secondary`). Page `bundles` `[]`; screen `event_mappings` `[]`.
- Saved command files: `readback_global.txt` has `-a pdi` on all 10 commands; `readback_urls.txt` has the real host (10 URLs). No placeholder, no invented alias.

## The answer's untested guesses
- U+2212 in a button label: works at run time and in the editor canvas (shows "−"). This is a new small fact for the prompt: a non-ASCII label stored as a JSON escape renders right.
- `itil` base-system id: true.
- "−" at 0 gives -1 (no floor): true.

## Hand fixes
None.

## Prompt problems found
None.

## Records on the instance
The 12 rows of `records.json`. Retrieved set `b591975b8484fc3890fbec6d3987499d`, local set `5b723b3283fc9b10d6401665eeaad311`. Files added: `readback/` (filled). T11/A builds on this.
