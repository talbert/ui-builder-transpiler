# T2 path C (Fluent), result

**Status: PASS.** Tester run 2026-11-30, about 00:45 to 00:49 Denver. dev435256, UI Builder 30.1.12, admin. SDK 4.14.3, alias `pdi`.

## Pre-flight (all read-only, all as the answer expects)
UI Builder 30.1.12; company code 906694; no registry row with path `uibm-w2`; `itil` exists; no scope `x_906694_uibm_w2`; no "UIBM W2 Counter" app config.

## Checks
| Letter | Status | Note |
|---|---|---|
| I | PASS | `npm install` (node_modules was missing), `npx now-sdk build`: success, no ERROR, no delete folder, 14 files, built page check clean. `npx now-sdk install -a pdi`: completed, rollback context `f0c2643a833c1b10d6401665eeaad30e`. No "Duplicate entry" in `syslog`. 14 `sys_metadata` rows in the app. |
| Q | PASS | `verify_readback.py --alias pdi`: 0 errors, 0 warnings, 1 note (V02, ACL role row `cce33c2b9ca14bbf94ce741a780b9aa8` bound to `itil`; expected), RESULT clean. ACL `x.906694.uibm-w2.*` active, admin_overrides, allow, read. |
| R | PASS | `/x/906694/uibm-w2/home`: "0", then "+" and "−" stacked (y 106 and 138). "+" x2 = 2, "−" x3 = -1. No console error. |
| B | PASS | Editor opens, no repair prompt. Tree: Body > Heading 1, Button 1, Button 2; no extra group node. Banner "Different application scope. The page is in UIBM W2 Fluent." Save disabled. |
| S | not run | Path C; banner recorded above. |
| N | not run | Impersonation is the plan's final step. |

## The answer's untested guesses and how they came out
- "−" as U+2212: works (button text code point `2212`).
- Stacked layout as the default: the buttons stack, as the answer said.

## Hand fixes
None.

## Prompt problems found
None. Small: the answer's apply steps run `npm install` only implicitly ("already done"), but `node_modules` was not in the folder. `npm install` was needed first. T11/C says "only when node_modules is missing", which is clearer. (Section 14.2, apply steps.)

## Records left
App `437caa1a62f9583ecc7a3346e0aa3ac4` "UIBM W2 Fluent" (14 rows; 15 after T11/C). `project/build.log`, `project/install.log`, `readback/`, `readback-after-T11/` added. No incident read or changed.
