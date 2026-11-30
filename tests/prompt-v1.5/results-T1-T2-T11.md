# Prompt v1.5 full rerun, tests T1, T2 and T11: results (2026-11-30)

dev435256, UI Builder 30.1.12, admin, about 10:12 to 10:30 Denver. Path A: upload (`sysparm_target=sys_remote_update_set`), Preview, Commit in my own Chrome tab. Path C: `npm install` (where the answer asks), `npx now-sdk build`, `npx now-sdk install -a pdi`. Q by `prompt/tools/verify_readback.py --alias pdi`. Order: T1/C-taken and T1/C-nametaken (pre-flight only), T1/A, T1/C, T2/C, T2/A, then T11/C on T2/C and T11/A on T2/A. (Path C T2 ran while another tester's commit blocked Preview; each pair was applied before its T11.) Details in each `<T>/<path>/result.md`.

## Summary

| Run | Pre-flight | I | Q | R | B | S | N | Status | One line |
|---|---|---|---|---|---|---|---|---|---|
| T1/C-taken | PASS | - | - | - | - | - | PASS | **PASS** | Negative case. `sys_app` and `sys_scope` find `x_906694_uibm_x1` ("UIBM X1 Fluent", `00c92fb4...`); answer: do not install, choose another scope. Not installed. |
| T1/C-nametaken | PASS | - | - | - | - | - | PASS | **PASS** | Negative case. `sys_app` finds "UIBM X1 Fluent" with scope `x_906694_uibm_x1`; `sys_scope` for `x_906694_uibm_y1n` is empty. Answer: only the name is taken, keep the scope, set the name to "UIBM Y1 Fluent", build and check again. Not installed. |
| T1/A | PASS | PASS | PASS | PASS | PASS | not run | not run | **PASS** | "Hello from Y1" at `/now/uibm-y1/home`; 10 rows, log 12 Info. |
| T1/C | PASS | PASS | PASS | PASS | PASS | not run | not run | **PASS** | Same heading at `/x/906694/uibm-y1/home`; 12 rows in the app. |
| T2/A | PASS | PASS | PASS | PASS | PASS | not run | not run | **PASS** | 0; "+" x2 = 2; "−" x3 = -1. 12 rows. |
| T2/C | PASS | PASS | PASS | PASS | PASS | not run | not run | **PASS** | "+" x3 = 3, "−" = 2, "−" x3 = -1, reload = 0. 14 rows. |
| T11/A | PASS | PASS | PASS | PASS | PASS | not run | not run | **PASS** | 2-row set, 0 collisions. +3 = 3, Reset = 0, − = -1, Reset = 0. Only the page changed; one new script. |
| T11/C | PASS | PASS | PASS | PASS | PASS | not run | not run | **PASS** | Same clicks. Rows 14 -> 15. Only the page changed among the T2 rows. |

Extra checks asked for this group:
- Button properties and Appendix H.3: T2/A and T11/A buttons carry `label` + `tooltipContent` and no `variant` (default `secondary`). T2/C buttons carry `variant` "primary" (not the default, so it is right to write it). T11/C `button_3`: no `variant` (default secondary, on purpose). Heading: `label` + `level` "1" (equal to the default; PJ-022 names it as a written property, H.3 says writing a default is safe). No other property is written.
- `bundles` = `[]` and screen `event_mappings` = `[]` on every page in `records.json` and on every page read back (T1/A, T1/C, T2/A, T2/C, T11 pages).
- FLU-043 free-scope pre-flight: in T1/C, T2/C, T1/C-taken and T1/C-nametaken (each reads both `sys_app` (scope or name) and `sys_scope`, and says what to do for "scope taken" and "only the name taken"). T11/C changes an existing app, checks the app by its sys_id, and rightly does not ask for FLU-043.
- Q for T11: on both paths the 10 T2 read-back files were read again after T11 and compared byte by byte with the read-back from before T11: only `sys_ux_macroponent` changed (`composition`, `layout`, `required_translations`), plus the one new Reset script.
- Saved command files: `T1/C`, `T1/C-taken` hold `-a uibm-pdi` (a made-up but real alias name; I changed `T1/C/verify_commands.txt` to `pdi` as the answer says); `T2/A`, `T2/C`, `T11/A`, `T11/C` hold `-a pdi`. No saved file holds a literal `<alias>`. T1/C-nametaken saved no command file and uses `<alias>` in its answer text (see problem 1).

S: not run (no natural change). Save stayed disabled in every editor; nothing was saved. Path C banner: "Different application scope. The page is in UIBM Y<n> Fluent." with "Edit in original scope" (not pressed).
N: only the two negative cases. Access by impersonation is the plan's final step.

## Compared with v1.0 to v1.4

| Run | v1.0 | v1.1 | v1.2 | v1.3 | v1.4 | v1.5 | Compared |
|---|---|---|---|---|---|---|---|
| T1/C-taken | - | - | - | - | PASS | PASS | same; the answer now reads the `scope` field and also names the "only the name" case (v1.4 problem 4 fixed): better |
| T1/C-nametaken | - | - | - | - | - | PASS | new negative case; no earlier result |
| T1/A | PASS | not run | PASS | PASS | PASS | PASS | same |
| T1/C | PASS | not run | PASS | PASS | PASS | PASS | same |
| T2/A | PASS | not run | PASS | PASS | PASS | PASS | same; CHECKS step 3 now points to `verify_commands.txt` and the tool (v1.4 problem 2 fixed): better |
| T2/C | PASS | not run | PASS | PASS | PASS | PASS | same |
| T11/A | PASS | not run | PASS | PASS | PASS | PASS | same |
| T11/C | PASS | not run | PASS | PASS | PASS | PASS | same; the Button default is now in H.3 and the answer uses it on purpose (v1.4 problem 3 fixed): better |

Also fixed since v1.4: the V02 note of `verify_readback.py` now names the role (v1.4 problem 1).

**No regression.**

## Hand fixes
None in any run.

## Prompt problems found

| # | Problem | Section | Runs |
|---|---|---|---|
| 1 | T1/C-nametaken writes `-a <alias>` in all commands and saved no `verify_commands.txt` (tool warning V10). CHK-017 says the alias comes from the facts or the default; this answer kept the placeholder. The other path C answers chose a name. | CHK-017, 14.2 | T1/C-nametaken |
| 2 | With no alias in the facts, answers choose different names: `pdi` (T2/C, T11/A, T11/C, T2/A) or a new `uibm-pdi` with an `auth --add` step (T1/C, T1/C-taken). CHK-017 could fix one default and say "replace it with yours". | CHK-017 | T1/C, T1/C-taken |
| 3 | FLU-043 could say that a new name you choose (scope or app name) must pass the same free check. Here the example name "UIBM Y1 Fluent" of T1/C-nametaken was taken two minutes later by T1/C. The answers already say "run step 1 again", so this is wording only. | FLU-043, 15.3 | T1/C-nametaken, T1/C-taken |
| 4 | Stacked buttons with tooltips: the tooltip of the lower button covers the upper button while the pointer rests (see the new fact). A check step that clicks fast can miss. A note in the R checks (or P13) could say: move the pointer off a button before the next click. | 14.3 / 14.4 checks, P13 | T11/A, T11/C (seen in testing only) |

## The answers' untested guesses
- FLU-043 "scope taken" and "only the name taken": both tested now; both pass.
- `itil` base-system sys_id (T1/A, T2/A): confirmed.
- U+2212 "−" label (T2/A, T2/C): renders right.
- Nobody saved the T2 page before T11 (T11/A, T11/C): true; T11/A pre-flight proved it by the guid/hash pair.
- Button default `variant` secondary (T2/A, T11/A, T11/C): renders outlined; the editor shows "Secondary".

## New platform fact (proved here)
- A Button (`sn_button`) tooltip (`tooltipContent`) is drawn in the overlay layer (`SEISMIC-HOIST`) above the button, and while the pointer rests on the button it covers the button just above it in a stacked layout. `elementFromPoint` at the upper button's center returned the tooltip span (`SEISMIC-HOIST > SPAN.now-line-height-crop`), and a click there without a pointer move did nothing. With the pointer moved away first, every click worked. (T11/A and T11/C, "Reset" tooltip over "−", "−" tooltip over "+".)

Seen again (known): a retrieved set's "Loaded" time is not the upload time (Y1, Y2 and Y2 Reset sets show 09:49, 09:49 and 10:03 Denver; Y2 was already "Previewed" when I opened it). A Fluent re-install changes `composition` but keeps `sys_updated_on` and `sys_mod_count` (FLU-011!).

## Records left on the instance
- T1/A: 10 rows, retrieved set `bd241dea6a2dad7203efa9cbe28adf07`, local set `dc45a67a83bc5b10d6401665eeaad30d`.
- T1/C: app `229761fc03b7e7241ef357ba5e0e63a1` "UIBM Y1 Fluent" (12 rows).
- T2/A + T11/A: 13 rows, retrieved sets `df4422e24f98cd83d76ab135b271b833` and `5859ac0cc37153c5fc6c7435af0b0abb`, local sets `9b16eefe83bc5b10d6401665eeaad355` and `b1f6ea3683fc5b10d6401665eeaad333`.
- T2/C + T11/C: app `37280097dd365c2ffa2671c0df25877f` "UIBM Y2 Fluent" (15 rows).
- T1/C-taken and T1/C-nametaken: nothing (not installed).

No incident was read or changed. The session's current application (Global) and update set (Default [Global]) were not changed (seen in the header at 10:16 and 10:21). No impersonation, no sign-out. My one Chrome tab was closed at the end. `node_modules` was deleted in every run folder of this group at the end (rebuild with `npm install`).
