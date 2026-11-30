# T2 path C (Fluent), result

**Status: PASS** (I, Q, R, B pass; S not run, as the answer says; N not run). Left installed for T11/C.

Tester run 2026-11-29, about 19:31 to 19:37 Denver. dev435256, UI Builder 30.1.12, SDK 4.14.3, alias `pdi`. Done exactly as `answer.md` says. No hand fix.

| Letter | Status | Note |
|---|---|---|
| I | PASS | `npm install`, build: "Build completed successfully", no ERROR, no `author_elective_update`, 14 files. `xml_to_records.py ... -o ../built.json` + `check_page.py`: clean. Install 19:32:12 to 19:32:20: "Installation completed", rollback `f00b9bea83701b10d6401665eeaad327`. No "Duplicate entry" in `syslog`. `sys_metadata` in the scope: 14 rows (as the answer says). |
| Q | PASS | `verify_readback.py`: 0 errors, 0 warnings, 1 note V02 (ACL role row `c0c7576595554ee0af81656fa34a837a`, bound to `itil`; expected by the answer). RESULT clean. |
| R | PASS | `/x/906694/uibm-v2/home`: "0", "+", "−". "+" twice: 2. "−" three times: -1. Tooltip "Add 1" shows on hover. No console error. |
| B | PASS | Editor opens, no repair prompt. Tree: Heading 1, Button 1, Button 2; client scripts listed. Banner: "Different application scope. The page is in UIBM V2 Fluent." (not pressed). |
| S | not run | Path C. Banner text as above. |
| N | not run | Final impersonation step. |

## Pre-flight
Version 30.1.12; company code 906694; no `x_906694_uibm_v2` app before; no `uibm-v2` registry row; `itil` one row.

## The answer's untested guesses and how they came out
- `CONCAT` with an empty literal: shows the number only. Works.
- Tooltips "Add 1" / "Take away 1": "Add 1" seen.
- `configAria` empty: not checked with a screen reader.

## Hand fixes
None.

## Prompt problems found
- Small: the answer's check step writes `../built.json`, so it overwrites the generator's own `T2/C/built.json`. Not a fault for the test, but a tester loses the generator's copy. Write to another name (for example `built-tester.json`).

## Records left on the instance
App "UIBM V2 Fluent" `e4129c18bd249fbfb57db741f91e3d96` (14 rows). Added: `readback/`, `readback-after-T11/`, `project/install.log`, `project/build.gen.log`; `built.json` was rewritten by the answer's step.
