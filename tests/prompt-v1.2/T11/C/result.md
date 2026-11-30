# T11 path C (Fluent, on top of T2/C), result

**Status: PASS** (I, Q, R, B pass; S and N not run).

Tester run 2026-11-29, about 19:38 to 19:46 Denver. dev435256, UI Builder 30.1.12, SDK 4.14.3, alias `pdi`. Done as `answer.md` says, from `T11/C/project/`. No hand fix.

| Letter | Status | Note |
|---|---|---|
| I | PASS | `now.config.json` = T2 scope and `scopeId` `e4129c18...`. `npm install`, build: "Build completed successfully", no ERROR, no `author_elective_update` (nothing deleted), 14 files. `xml_to_records.py --plain` + `check_page.py`: clean. Install 19:40:06 to 19:40:15: "Installation completed", rollback `f0dc1fe683b01b10d6401665eeaad3a9`. No "Duplicate entry". `sys_metadata` in the scope: 14 before, 14 after (pre-flight 3 and the check match). |
| Q | PASS | `verify_readback.py records.json readback/` (page row): 0/0/0, clean. Other T2 rows unchanged: the T2/C record list read again (`T2/C/readback-after-T11/`) shows CHANGED only for page `ee7045ca...` in `composition`, `layout`, `required_translations`; the other rows equal T2 (1 note V02, the ACL role row, as in T2). Still 2 client scripts (no new row). |
| R | PASS | `/x/906694/uibm-v2/home`: "0", "+", "−", "Reset". "+" x3: 3. Reset: 0. "−": -1. Reset: 0. No console error. |
| B | PASS | Editor opens, no repair prompt. Tree: Heading 1, Button 1, Button 2, Button 3. Button 3 Events: "Button clicked" > "Set client state parameter". Banner "Different application scope. The page is in UIBM V2 Fluent." Not saved. |
| S | not run | Path C (the answer says so). |
| N | not run | Final impersonation step. |

## Pre-flight
1. No UI Builder tab of mine was open on the page.
2. The `transform` in a copy was **not run**: the answer asks for it only "if you are not sure". I was sure: T2/C was installed 8 minutes before, and I opened the editor only read-only. (In v1.0 this diff was never empty; see v1.0 T11 problem 1.)
3. `sys_metadata` count: 14.

## The answer's untested guesses and how they came out
- P15 no-code handler (`EVENT` target `sn_uxf.MACROPONENT_STATE_UPDATE_REQUESTED`, payload `{"propName":"count","value":0}`) instead of a third script: works at run time and shows in the editor as "Set client state parameter".
- Tooltip "Set back to 0": not hovered.

## Hand fixes
None.

## Prompt problems found
- Same small one as T2/C: the check step writes `../built.json` and overwrites the generator's `built.json` in `T11/C/`.
- Not a problem, a confirmation: after the install the page content changed, but `sys_updated_on` (2026-11-30 02:32:16, the T2 install time) and `sys_mod_count` (0) did not move. Prompt v1.2 Appendix D.6 already says this.

## Records left on the instance
Page `ee7045caa8124ab5b00560b1eadfbee1` changed; nothing added. Rollback context `f0dc1fe683b01b10d6401665eeaad3a9`. Added: `readback/`, `project/install.log`, `project/build.gen.log`; `built.json` rewritten by the answer's step.
