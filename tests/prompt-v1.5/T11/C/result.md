# T11 path C (change of the T2/C Fluent app), result

Tester run 2026-11-30, about 10:21 to 10:27 Denver, on top of T2/C. dev435256, UI Builder 30.1.12, admin.

**Status: PASS.**

| Letter | Status | Note |
|---|---|---|
| Pre-flight | PASS | `sys_app` `sys_id=37280097...`: 1 row, scope `x_906694_uibm_y2`, "UIBM Y2 Fluent". `sys_metadata` of the scope before: 14 rows (as said). Step 3 (transform) not needed: nobody edited the page. The answer changes the T2 project (same `scopeId`, keys kept); FLU-043 does not apply to a change, and the answer does not ask for it (right). |
| I | PASS | `npm install` OK; build: "Build completed successfully", no ERROR; no delete folder; 15 files; `check_page.py dist/built-records.json` clean. The source diff against T2/C is only the new node, layout item, translations and the new script `Record()`. `npx now-sdk install -a pdi` at 10:22: "Installation completed". |
| Q | PASS | syslog "Duplicate entry": none. `sys_metadata` of the scope: 15 rows (14 + the script `cae960f4...`). `verify_readback.py` on all 13 records: 0/0/1 (V02, role bound by name), clean. Script row: "UIBM Y2 Counter Reset", macroponent `06c58219...`, `default`, `macroponent`. Only-the-page check: the 10 T2/C read-back files read again (`readback-T2-rows/`) and compared byte by byte with `T2/C/readback/`: only `sys_ux_macroponent.json` differs (`composition`, `layout`, `required_translations`). `bundles` `[]`, screen `event_mappings` `[]`. `button_3`: `label`, `tooltipContent` (default secondary, chosen on purpose so it looks different from the two primary buttons). |
| R | PASS | `/x/906694/uibm-y2/home`: "0", "+", "−" (primary) and "Reset" (outlined). +3 -> 3, Reset -> 0, − -> -1, Reset -> 0. No console error. (Clicks made with the pointer moved away first; see the tooltip note in `T11/A/result.md`.) |
| B | PASS | No repair prompt; tree Heading 1, Button 1, Button 2, Button 3. Banner "Different application scope. The page is in UIBM Y2 Fluent." with "Edit in original scope". Save disabled. |
| S | not run | path C |
| N | not run | needs impersonation |

Seen again (known, FLU-011!, 6.5 trap 11): the install changed the page's `composition` but its `sys_updated_on` (17:18:16 UTC) and `sys_mod_count` (0) stayed the same.

## The answer's untested guesses
- Default Button variant secondary for Reset: renders outlined, as expected.
- Its own check sequence (−  twice -> -2) was replaced by the plan's sequence; both work.

## Hand fixes
None.

## Prompt problems found
None.

## Records on the instance
App `37280097dd365c2ffa2671c0df25877f`: page changed, script `cae960f4e61c433f9edff73058af36cf` new (15 rows). Rollback context `42d6aef283fc5b10d6401665eeaad32a`. Files added: `readback/`, `readback-T2-rows/`, `before/c_meta.json`, `c_after.json`, `project/install.log`.
