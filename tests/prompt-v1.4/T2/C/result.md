# T2 path C (Fluent), result

Tester run 2026-11-30, about 01:55 to 01:57 Denver. dev435256, UI Builder 30.1.12.

**Status: PASS.**

| Letter | Status | Note |
|---|---|---|
| Pre-flight | PASS | Has the free-scope check (FLU-043): `sys_app`/`sys_scope` for `x_906694_uibm_x2` / "UIBM X2 Fluent" returned 0 rows. Path check found only the Global `uibm-x2` row of T2/A (no clash, as the answer says). |
| I | PASS | Build OK, no ERROR, no delete folder; `check_page.py dist/built-records.json` clean (14). Install completed (rollback `52a23c7283305b10d6401665eeaad34b`). No "Duplicate entry". `sys_metadata` of scope `1b404a8b9f8fd3a0fdda4c2dcb3597bd`: 14 rows (as the answer says). |
| Q | PASS | `verify_readback.py`: 0 errors, 0 warnings, 1 note (V02 role row, expected), clean. `bundles` `[]`, screen `event_mappings` `[]`; buttons have only `label`, `variant`. ACL `x.906694.uibm-x2.*` active, allow; role `itil`. |
| R | PASS | `/x/906694/uibm-x2/home`: "0", "+" and "−" stacked. "+" x2 = 2, "−" x3 = -1; real mouse click on "+" -> 0. No console error. |
| B | PASS | No repair prompt; tree Heading 1, Button 1, Button 2; both scripts listed. Banner "Different application scope. The page is in UIBM X2 Fluent." Save disabled. |
| S | not run | Path C. |
| N | not run | Needs impersonation. |

## The answer's untested guesses
- U+2212 label: works.
- `variant` `primary` written on both buttons: both render filled (primary).

## Hand fixes
None.

## Prompt problems found
None. (The v1.3 problem "npm install said done but node_modules missing" did not come back: `node_modules` was in the folder.)
