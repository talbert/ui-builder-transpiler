# T5 path C (Fluent), round 2, result

**Status: PASS** (pre-flight, I, Q, R, B pass; S not run; N: admin reads only). No hand fix.

Tester run 2026-12-25, 00:56 to 01:16 Denver. dev435256, UI Builder 30.1.12, admin. now-sdk 4.14.3 in the project.

## Pre-flight (answer steps 0 and 1)

`npm install` had no error. All reads with `-a pdi`, as printed.

| Read | Result | Expected |
|---|---|---|
| `sys_app` scope `x_906694_uibm_l5` or name "UIBM L5 Fluent" | empty | empty |
| `sys_scope` `x_906694_uibm_l5` | empty | empty |
| company code | 906694 | 906694 |
| path `uibm-l5` and child paths | empty | no `x_906694_` row |
| ACL `x.906694.uibm-l5.*` | empty | empty |
| role `itil` | one row | one row |

## Checks

| Letter | Status | Note |
|---|---|---|
| I | PASS | `new-scope-id` gave `4a3b12905dce5f47062e0cc988ba8289`. Build: "Build completed successfully", no ERROR, "the install deletes nothing", 12 files, `check_page.py` 0/0/0 clean. `npx now-sdk install -a pdi`: "Installation completed" (00:59:24 to 00:59:32 Denver), rollback context `35a51d3a83511f50d6401665eeaad31e`. syslog "Duplicate entry": 0 rows. `sys_metadata` of the app: 12 rows, as the answer says. |
| Q | PASS | 9 commands, all `-a pdi`; `verify_readback.py`: 0 errors, 0 warnings, 1 note V02 (the role row is `4b381391715e4fb799f9f43a3013deab`, role `itil`), RESULT clean. The answer said V02 is normal. |
| R | PASS | `/x/906694/uibm-l5/home`: first load good within 10 s. Three cards in one row at 1440, 1070 and 768 px, one per row at 375 px. Card padding 16px, gap 16 px, 16 px of space at the page edges. No sideways scroll, no console error. No control to press. |
| B | PASS | The editor URL opened at the first load, with no repair prompt. Banner "Different application scope. The page is in UIBM L5 Fluent." Tree: Container 1/2/3, each with its Heading; canvas shows One, Two, Three. Save disabled, never pressed. |
| S | not run | Read only by the rules of this round. |
| N | admin reads only | ACL `x.906694.uibm-l5.*` `b88de4d8ade74deba3b487bb4b89b6bc`: active, read, allow, admin_overrides true, advanced false; one role row, `itil`. Impersonation: not run. |

## Card sizes (getBoundingClientRect, ids `item-container_1..3`)

| Width | One | Two | Three |
|---|---|---|---|
| 1070 px window; 1440, 768 and 641 px frames (row; x 16 / 109.8 / 201.9, y 68) | 77.8 x 88 | 76.1 x 88 | 92.4 x 88 |
| 640 px frame (column, x 16, y 68 / 172 / 276) | 608 x 88 | 608 x 88 | 608 x 88 |
| 375 px frame (column, x 16, y 68 / 172 / 276) | 343 x 88 | 343 x 88 | 343 x 88 |

Frames: same origin, in my own tab; I did not resize the shared window. The numbers are the same as on path A.
Equal widths in the row: no; the answer says so.

## Hand fixes
None. I filled in the project folder and the tools folder, as the answer asks.

## Prompt problems found
A-1 and A-2 of `../A/result.md` (row width, space below the card title) apply here too. Nothing else.

Fixed since round 1: no scratch folder paths in the commands.

## Records left on the instance
App `4a3b12905dce5f47062e0cc988ba8289` "UIBM L5 Fluent" (12 rows), rollback context `35a51d3a83511f50d6401665eeaad31e`. No incident made or changed. Added in `project/`: `build.log`, `install.log`, `dist/`, `target/`, `readback/`, `readback.sh`, `package-lock.json`, the real `scopeId`. `node_modules` deleted.
