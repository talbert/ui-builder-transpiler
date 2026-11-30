# T11 path A (change of the T2/A page), result

Tester run 2026-11-30, about 01:57 to 01:59 Denver, on top of T2/A. dev435256, UI Builder 30.1.12, admin.

**Status: PASS.**

| Letter | Status | Note |
|---|---|---|
| Pre-flight | PASS | Check 1: newest `sys_update_xml` of the page in a local set = `0a7fa6fd5c09233a31934f8b30a2c4e9` / `-152141701` (the T2 commit), so the file is right. Check 2: no "UIBM X2 Counter Reset" script. Check 3: Button `d37ce8ab...` exists. |
| I | PASS | Preview "Succeeded", Collisions 0, Total 2, 0 preview problems; Commit OK. Local set `4d23bc7683305b10d6401665eeaad34d` complete, 2 rows (page and new script), log 4 rows, all Info. |
| Q | PASS | `verify_readback.py` on the 2 rows: 0/0/0, clean. Only-the-page check: all 10 T2/A read-back files read again after T11 (`readback-T2-rows/`) and compared byte by byte with `T2/A/readback/` from before: only `sys_ux_macroponent` differs, in `composition`, `layout` and `required_translations`. All other T2 rows (app config, registry, 2 properties, screen type, route, 2 old scripts, screen, ACL, ACL role) are the same. `bundles` still `[]`; screen `event_mappings` still `[]`. New node `button_3` has `label`, `tooltipContent`, `variant`. |
| R | PASS | `/now/uibm-x2/home`: "0", "+", "−", "Reset" stacked (Reset 72x32 at y 170). +3 -> 3, Reset -> 0, − -> -1, Reset -> 0. Real mouse clicks: "+" -> 1, "Reset" -> 0. No console error. |
| B | PASS | No repair prompt; tree Heading 1, Button 1, Button 2, Button 3; Button 3 Events: "Button clicked" > "Execute - Client script, UIBM X2 Counter Reset". Save disabled; nothing saved. |
| S | not run | No natural change. |
| N | not run | Needs impersonation. |

## The answer's untested guesses
- P9 "nobody saved the page after T2": true; pre-flight check 1 proved it.
- Rollback by Back out: not tested (not asked).

## Hand fixes
None.

## Prompt problems found
None.
