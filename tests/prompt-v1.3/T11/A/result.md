# T11 path A (change of the T2/A page), result

**Status: PASS.** Tester run 2026-11-30, about 00:48 to 00:52 Denver. dev435256, UI Builder 30.1.12, admin. Applied on top of T2/A.

## Pre-flight (all read-only, all as the answer expects)
1. Newest local version of `sys_ux_macroponent_1b77add698c0451ca50b960cd5c9ea4a`: `update_guid` `e686144214eb69e0c78acaf2e4892f10`, `payload_hash` `-85235327`, in the T2/A local set. This is the pair the file names, so the file was imported as it is.
2. `sys_ux_client_script` `06fab69a66b248149d8a703161dae953`: does not exist (free).
No UI Builder tab was open on the experience at import time.

## Checks
| Letter | Status | Note |
|---|---|---|
| I | PASS | Retrieved set "UIBM W2 Counter Reset" `a9aa531b7b8a6ae9c4dc8bc15aed7a5a`. Preview: Inserted 1, Updated 1, Collisions 0, Total 2, no problems (no "newer local update" collision). Commit succeeded. Local set `7b83e87e833c1b10d6401665eeaad3ae` complete, 2 `sys_update_xml` rows (page, new script), log 4 rows, all Info. |
| Q | PASS | `verify_readback.py` on the T11 records: 0/0/0, clean. **Only the page and the new script changed:** the 12 T2 rows read before T11 all had `sys_mod_count` 0; after T11 only the page has `sys_mod_count` 1; the 10 other T2 rows are the same. The T2 record list read again (`T2/A/readback-after-T11/`) differs only on the page row, in `composition` and `required_translations` (the Container keeps its layout inside `composition`). |
| R | PASS | `/now/uibm-w2/home`: "0" and "+", "−", "Reset" in one row (x 0 / 57 / 117, y 106). "+" x3 = 3, Reset = 0, "−" = -1, Reset = 0. No console error. |
| B | PASS | Editor URL opens, no repair prompt. Tree: Body > Heading 1, Container 1 > Button 1, Button 2, Button 3; no extra group node. Button 3 > Events: "Button clicked" > "Execute - Client script" "UIBM W2 Counter Reset". Client scripts list shows "UIBM W2 Counter Reset". Not saved; afterwards the page still has only the 4 known `sys_update_xml` versions. |
| S | not run | No natural change. |
| N | not run | Check 6 needs impersonation (plan's final step). |

## The answer's untested guesses and how they came out
- Default "nobody saved the page in UI Builder since T2": true; pre-flight 1 proved it.
- `update_guid_history` built by `--previous` on the T2 file: the preview found no collision, so the history named the current local version. Works.
- Reset as `secondary`, after "−" in the same row: shows as described.
- The page keeps the T2 created fields with `sys_mod_count` 1: the page row now has `sys_mod_count` 1.

## Hand fixes
None.

## Prompt problems found
None.

## Records left
Page `1b77add698c0451ca50b960cd5c9ea4a` (changed), new script `06fab69a66b248149d8a703161dae953`; retrieved set `a9aa531b7b8a6ae9c4dc8bc15aed7a5a`, local set `7b83e87e833c1b10d6401665eeaad3ae`. Added `readback/`. No incident read or changed.
