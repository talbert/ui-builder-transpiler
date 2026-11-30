# T11 path C (change of the T2/C project), result

Tester run 2026-11-30, about 01:59 to 02:01 Denver, on top of T2/C. dev435256, UI Builder 30.1.12.

**Status: PASS.**

| Letter | Status | Note |
|---|---|---|
| Pre-flight | PASS | App `1b404a8b...` = "UIBM X2 Fluent", `x_906694_uibm_x2`; 14 rows before; new script sys_id free. Same `now.config.json` as T2/C; `keys.ts` differs from T2/C only by the new key. The FLU-043 free-scope check correctly does not apply (existing app). Step 2 (transform) not needed: nobody changed the page. |
| I | PASS | Build OK, no ERROR, no delete folder, 15 files; `check_page.py` clean. Install completed (rollback `85a3b0f683305b10d6401665eeaad3ea`). No "Duplicate entry". 15 rows in the scope (14 + 1). New script row: `macroponent` `444d2673...`, type default, target macroponent. |
| Q | PASS | `verify_readback.py` on the whole app (13 records): 0 errors, 0 warnings, 1 note (V02 role row, expected), clean. Only-the-page check: the 10 T2/C read-back files read again (`readback-T2-rows/`) and compared byte by byte with `T2/C/readback/`: only the page differs (`composition`, `layout`, `required_translations`). All other T2 rows are the same. `bundles` `[]`; `button_3` has only `label`. |
| R | PASS | `/x/906694/uibm-x2/home`: "0", "+", "−", "Reset" stacked; Reset is outlined (secondary). +3 -> 3, Reset -> 0, − -> -1, Reset -> 0. Real mouse clicks: "+" then "Reset" -> 0. No console error. |
| B | PASS | No repair prompt; tree Heading 1, Button 1..3; Button 3 Events: "Button clicked" > "Execute - Client script, UIBM X2 Counter Reset". Banner "Different application scope. The page is in UIBM X2 Fluent." Save disabled. |
| S | not run | Path C. |
| N | not run | Needs impersonation. |

## The answer's untested guesses
- "Reset writes only `label`, so it takes the Button's default `variant`; I expect a secondary (outlined) button": **confirmed.** At run time Reset is outlined; in UI Builder the Variant field of Button 3 shows "Secondary".

## Hand fixes
None.

## Prompt problems found
- Tool, small: the V02 note text shows an empty sent value ("sent ``"). Same as T1/C. (tools, `verify_readback.py`.)
- Appendix H: add the Button default `variant` = secondary (proved here), so answers need not guess.
