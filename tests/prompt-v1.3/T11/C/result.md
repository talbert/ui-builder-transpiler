# T11 path C (change of the T2/C Fluent app), result

**Status: PASS.** Tester run 2026-11-30, about 00:49 to 00:52 Denver. dev435256, UI Builder 30.1.12, admin. SDK 4.14.3, alias `pdi`. Applied on top of T2/C.

## Pre-flight
- Apply step 1 (transform in a copy) skipped: nobody changed the page after the T2/C install (the T2/C install was a few minutes before, and its page row still had `sys_mod_count` 0).
- No UI Builder tab was open on the experience.
- Step 4: `sys_metadata` with `sys_scope=437caa1a62f9583ecc7a3346e0aa3ac4`: 14 rows (as expected).
- The new script id `33fccf1a993046998077f5fdb88197e6` did not exist.
- `now.config.json` is the same as T2/C (same `scopeId`), so the install changes the T2 app, as the answer says.

## Checks
| Letter | Status | Note |
|---|---|---|
| I | PASS | `npm install` (node_modules missing; the answer says to run it then), build: success, no ERROR, no delete folder, 15 files, built page check clean (15 records). Install: completed, rollback context `0ca3647e833c1b10d6401665eeaad339`. No "Duplicate entry" in `syslog`. Row count 14 -> 15. |
| Q | PASS | `verify_readback.py` on the T11 records: 0/0/0, clean. **Only the page and the new script changed:** the T2 record list read again (`T2/C/readback-after-T11/`) differs only on the page row (`composition`, `layout`, `required_translations`); every other T2 row is the same. The two old client scripts keep `sys_updated_on` 07:45:44 UTC (the T2 install). |
| R | PASS | `/x/906694/uibm-w2/home`: "0", then "+", "−", "Reset" stacked (y 106 / 138 / 170). "+" x3 = 3, Reset = 0, "−" = -1, Reset = 0. No console error. |
| B | PASS | Editor opens, no repair prompt. Tree: Body > Heading 1, Button 1, Button 2, Button 3. Button 3 > Events: "Button clicked" > "Execute - Client script" "UIBM W2 Counter Reset". Banner "Different application scope. The page is in UIBM W2 Fluent." Save disabled. |
| S | not run | Path C. |
| N | not run | Impersonation is the plan's final step. |

## The answer's untested guesses and how they came out
- Default "nobody changed the page since the T2 install": true.
- Reset as `primary`, `md`, last: shows as described (stacked under "−").

## Observation (already in prompt v1.2 Appendix D.6; not new)
After the install the page content changed, but the page row kept `sys_mod_count` 0 and `sys_updated_on` 2026-11-30 07:45:44 UTC (the T2 install time). So `sys_mod_count` cannot show a path C change; the read-back of the fields can.

## Hand fixes
None.

## Prompt problems found
None.

## Records left
App `437caa1a62f9583ecc7a3346e0aa3ac4` now 15 rows (new script `33fccf1a993046998077f5fdb88197e6`). `project/build.log`, `project/install.log`, `readback/` added. No incident read or changed.
