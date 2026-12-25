# T7 path A (update set XML), result

**Status: PASS** (pre-flight, I, Q, R, B pass; S not run; N not run)

Tester run 2026-12-24, 23:11 to 23:33 Denver time. dev435256, UI Builder 30.1.12.

| Letter | Status | Note |
|---|---|---|
| Pre-flight | PASS | Path `uibm-k7` (read before the T7/C install), ACL `now.uibm-k7.*`, app config, list menu, category, audience: all empty. `itil` = `282bf1fac6112285017366cb5f867469`, no `sed` needed. Log: `tester/preflight.log`. |
| I | PASS | Step 2, **way B** (local build of `record-page-source`, not installed): no ERROR, exactly one `sys_ux_macroponent_*.xml`. Step 3: "wrote records.spliced.json: 30 rows", 0 client scripts, 67 other sys_ids named. Step 4: "wrote uibm_k7_workspace.xml: 155065 bytes, 30 rows", 0 errors, 0 warnings, 85 notes, RESULT clean. Upload 23:15; Preview "Succeeded in 2 Seconds", Inserted 30, Collisions 0, Total 30, 0 rows in `sys_update_preview_problem`; Commit "Succeeded in 2 Seconds". |
| Q | PASS | Local set `d32e7c7e831ddb50d6401665eeaad30a` (complete), 30 `sys_update_xml` rows, no Error in the log. `verify_readback.py records.spliced.json readback --alias pdi --global`: 0 errors, 0 warnings, 0 notes, RESULT clean. |
| R | PASS | `/now/uibm-k7/home`: "You don't have any dashboards yet". List page by a real click on the icon, then "Lists" > "UIBM K7 Active incidents": 258 rows, the four columns. A real click on INC0010834 opened `/now/uibm-k7/record/incident/807e70fe831ddb50d6401665eeaad3c3` with the full form and Save. No "+" in the tab bar. Workspaces menu: not there on the first try, there after a reload, as the answer says. Console: one `HTTP_ERROR_OCCURRED` on the first load of the home page, none on the list and the record page. |
| B | PASS | The answer's address opened "UIBM K7 Workspace Record Default" within 30 s, scope Global, right tree, no repair prompt, 2 warnings. Not saved. |
| S | not run | |
| N | not run | The access check of the answer needs impersonation. |

## Why way B
The answer marks way B (the page from a local build that is never installed) as not fully tested. Way A was tested in earlier rounds, and T8/A of this round uses it. So I took way B here. **It works**: import, read-back, run time and editor are all clean. The spliced page differs from the way A page only in its name and in three empty fields that the build does not write (`extension_point`, `keyboard_shortcuts`, `required_sys_props`).

The build ran with `-a pdi` added (tester rule; the answer's offline build has no alias).

## Hand fixes
None.

## Prompt problems found
1. Small: the run-time check does not say to click "Lists" (see `T7/C/result.md`).
2. Small: `cd` and `T=` hold the generator's own folders.
3. Way B can now be marked as tested.

## Records left
The 30 rows; retrieved set `6a1dd7e2748f2587c03418550d24da90`, local set `d32e7c7e831ddb50d6401665eeaad30a`. Registry `2bbefe541c89495692925fdf806c4727`, page `b97b8a86318e44d2a13bb3fbffbe27e9`, ACL `96a039c4b4de49ab9176bd5763cf9a51`. `node_modules/` of `record-page-source` deleted. The session's application (Global) and update set (Default [Global]) were not changed.
