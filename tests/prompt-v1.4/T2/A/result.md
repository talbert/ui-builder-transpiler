# T2 path A (update set XML), result

Tester run 2026-11-30, about 01:53 to 01:55 Denver. dev435256, UI Builder 30.1.12, admin.

**Status: PASS.**

| Letter | Status | Note |
|---|---|---|
| Pre-flight | PASS | Version 30.1.12; no registry with path `uibm-x2`; `itil` = `282bf1fac6112285017366cb5f867469`; no Global app config "UIBM X2 Counter". |
| I | PASS | Preview "Succeeded", Collisions 0, Total 12, 0 preview problems; Commit OK. Local set `e442b8be83fc1b10d6401665eeaad344` complete, 12 `sys_update_xml` rows, log 14 rows, all Info. |
| Q | PASS | `verify_readback.py`: 0/0/0, RESULT clean (12 rows). `bundles` `[]`, screen `event_mappings` `[]`. `propertyValues`: heading `label`, `level`; buttons `label`, `tooltipContent`, `variant` (all set by the answer). ACL `now.uibm-x2.*` active, allow, admin_overrides; role `itil`. |
| R | PASS | `/now/uibm-x2/home`: "0", then "+" and "−" stacked (41x32 each, at y 106 and 138). "+" x3 = 3, "−" = 2, "−" x3 = -1. One real mouse click on "+" too: -1 -> 0. No console error. |
| B | PASS | No repair prompt; tree Heading 1, Button 1, Button 2, no extra group; client scripts "UIBM X2 Counter Add one" and "... Take away one" listed. Button 1 Events: "Button clicked" > "Execute - Client script, UIBM X2 Counter Add one". Save stayed disabled; nothing saved. (I opened the preset picker of Button 1 by a mis-click and pressed Cancel; no change.) |
| S | not run | Optional; no natural change. |
| N | not run | Needs impersonation. |

## The answer's untested guesses
- "−" label as U+2212: shows as "−" on the button and in the editor Label field. Works.
- Two buttons with two scripts on one page: both work.
- Stacked layout: buttons one under the other, as planned.

## Hand fixes
None.

## Prompt problems found
- Small: CHECKS_AFTER_APPLY step 3 first lists ten `now-sdk query` lines with no `-f` and no output file (`R=$PWD/readback` is set but not used), then says the real commands come from `verify_readback.py`. A user may run the first list for nothing. Give only the tool line. (Section 14.4.)
