# T11 path C (second wave on T2/C), result

Tester run 2026-12-24, 23:31 to 23:38 Denver. dev435256, UI Builder 30.1.12, admin. now-sdk 4.14.3 (project), always `-a pdi` (the answer's commands have it). Applied in the user's own project `T2/C/project`, as the answer says (installed 23:21; never saved in UI Builder). There is no `request.md` in this folder; I used the T11 text of `tests/prompt-v1/PLAN.md` with K2.

**Status: PASS.**

| Letter | Status | Note |
|---|---|---|
| Pre-flight | PASS | Step 1: scope `x_906694_uibm_k2`; `scopeId` `c4fa5cb0673ffbdbadacb951b53c1fec` = the one `sys_app` row; `keys.ts` is there; `npm install` (no `node_modules`); both `diff` commands say "the same". Step 2: read-back against the old `records.json`: 0 errors, 0 warnings, 1 note V02 (role row); `sys_metadata`: 14 rows, as the answer says. |
| I | PASS | Copied the 2 files. Build: no ERROR, "the install deletes nothing", 15 files (14 before), `check_page.py` clean. `keys.ts` got one new entry, `5b4b6fb529a94a25bfdf0edb4de6a6d5`. Install completed at 23:33; rollback context `7af149fa839ddb50d6401665eeaad3a4`. syslog "Duplicate entry": none. `sys_metadata`: 15 rows, and the only new one is the client script. |
| Q | PASS | 0 errors, 0 warnings, 1 note V02 (role row `a911abddf14f4b92b9040dc314fd3def`, bound to `itil`; the answer named this note). RESULT clean. |
| R | PASS | `/x/906694/uibm-k2/home`, real clicks: starts at "0" (the first load was not white after 10 seconds); "+" three times: "3"; Reset: "0"; "−": "-1"; Reset: "0"; "+": "1". No console error. |
| B | PASS | Editor URL of the answer: no repair prompt; tree Body > Heading 1, Button 1, Button 2, Button 3. Button 3 > Events: "Button clicked" > "Execute - Client script", UIBM K2 Counter Reset. Banner "Different application scope. The page is in UIBM K2 Fluent." (the answer named it). Save disabled. Not saved. |
| S | not run | |
| N | not run | Impersonation is the plan's final step. |

## Nothing else changed
Read-back before and after: of the 12 records, only the page row differs, in `composition`, `layout` and `required_translations`. The three old nodes and layout items are equal; only `button_3` is new. No second app: one `sys_app` row has the scope `x_906694_uibm_k2`. No second copy: one registry row in the app, one route ACL role row (the same `sys_id` as in T2), and each counter script once.

## Sizes and placement
Same as T11/A: Reset below "−", about 74 x 32 px, no gap and no padding.

## Shape checks
`button_3` holds only `label`. The new script has only a comment block before `function handler`.

## The answer's untested guesses
- "This exact source has not been installed": it works. 14 to 15 files and 14 to 15 rows: true.
- The writer was not sure that the check with the old `records.json` before the change would be clean: it was (only the expected V02 note).

## Hand fixes
None. The answer's own steps took `scopeId` and `keys.ts` from the user's project; nothing was put in by hand.

## Prompt problems found
None that blocked. The answer chose a way that the prompt does not give: deliver the changed files, copy them into the installed project, check `scopeId` = `sys_app.sys_id`, never run `new-scope-id`. It worked and made no second app, so it is worth a rule and a ready command block for a change on path C. The same holds for the read-back with the old `records.json` before the change.

## Records on the instance
App `c4fa5cb0673ffbdbadacb951b53c1fec`: page `820067c1bbe74fd8bfacefdfe54efb07` changed, new client script `5b4b6fb529a94a25bfdf0edb4de6a6d5`; 15 rows.
Files changed in `T2/C/project` by the answer's steps: `src/fluent/uibm_k2.now.ts`, `records.json`, `src/fluent/generated/keys.ts`, `dist/`, `build.log`, `install.log`; added: `readback_before/`, `readback_after/` and their two `.sh` files. So the T2 source is now the T11 source; `T11/C/project` is as delivered. `node_modules` removed.
