# T11 path C (change of the T2/C app), result

Tester run 2026-11-30, about 13:41 to 13:44 Denver. dev435256, UI Builder 30.1.12, admin. now-sdk 4.14.3. Run on top of T2/C of this rerun.

**Status: PASS.**

| Letter | Status | Note |
|---|---|---|
| Pre-flight | PASS | Same `scope`, `scopeId` `3331ec90...` and name as T2/C; `src/fluent/generated/keys.ts` equal to the T2/C file. Step 2 (transform) not needed: nobody changed the page after the T2/C install. Step 3: `sys_metadata` = 14. No FLU-043 step: right, this is not a new app. |
| I | PASS | `npm install`; build "Build completed successfully", no ERROR, no delete folder, 14 files with the same names as the T2/C build, `check_page.py` clean. `npx now-sdk install -a pdi` at 13:42:28: "Installation completed" (rollback `2f8457b283389b10d6401665eeaad3ef`). Syslog "Duplicate entry": empty. `sys_metadata`: **14** (no new row, as the answer says). |
| Q | PASS | `verify_readback.py ../records.json ../readback --alias pdi`: 10 commands, `-a pdi`; then 0 errors, 0 warnings, 1 note V02, RESULT clean. **Other rows unchanged:** comparing this read-back with T2/C `records.json` shows only the page row changed (`composition`, `required_translations`); every other row is as T2 wrote it. |
| R | PASS | `/x/906694/uibm-n2/home`: `0`, "+", "−", "Reset" in one row. "+" x3 = 3; Reset = 0; "−" = -1; "−" = -2; Reset = 0. No console error. |
| B | PASS | Editor: no repair prompt; Body > Heading 1, Container 1 > Button 1, 2, 3; Button 3 Events: "Button clicked" > "Set client state parameter". No extra group node. Banner: "Different application scope. The page is in UIBM N2 Fluent." with "Edit in original scope" (not pressed). Save disabled. |
| S | not run | path C |
| N | not run | not asked for T11 |

## The answer's untested guesses
- No-code Reset (P15, `EVENT` target `sn_uxf.MACROPONENT_STATE_UPDATE_REQUESTED` with `{"propName":"count","value":0}`): works. So T11/C adds no client script, unlike T11/A.
- Number value 0 in the set-state payload (A.1 uses a boolean): works.
- The answer said Reset -> 0, "−" x2 = -2 -> Reset = 0: true.

## Seen (known fact)
The re-install changed `composition`, but the page row still has `sys_mod_count` 0 and `sys_updated_on` 20:38:09 UTC (the T2/C install time). All 14 rows show the same. Known from v1.5 (FLU-011!): do not judge a Fluent re-install by these two fields.

## Hand fixes
None.

## Prompt problems found
None.

## Records on the instance
App `3331ec90a6af49e4d8c0d6eef94005ea` "UIBM N2 Fluent", 14 rows; the page `03366b7d48724595a021aefecb363e8f` has `button_3`. Added: `readback/`, `project/install.log`, `project/dist/built-records.json`. `node_modules` deleted at the end.
