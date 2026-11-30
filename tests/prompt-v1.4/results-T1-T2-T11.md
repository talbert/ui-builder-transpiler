# Prompt v1.4 full rerun, tests T1, T2 and T11: results (2026-11-30)

dev435256, UI Builder 30.1.12, admin, about 01:47 to 02:01 Denver. Path A: upload (with `sysparm_target=sys_remote_update_set`), Preview, Commit in my own Chrome tab. Path C: `npm install`, `npx now-sdk build`, `npx now-sdk install -a pdi`. Q by `prompt/tools/verify_readback.py --alias pdi`. Order: T1/C-taken (pre-flight only), T1/A, T1/C, T2/A, T2/C, then T11/A on T2/A and T11/C on T2/C. Details in each `<T>/<path>/result.md`.

## Summary

| Run | Pre-flight | I | Q | R | B | S | N | Status | One line |
|---|---|---|---|---|---|---|---|---|---|
| T1/C-taken | PASS | not run | not run | not run | not run | not run | PASS | **PASS** | Negative case. `sys_app` and `sys_scope` both found `x_906694_uibm_w1` ("UIBM W1 Fluent", `41619ad4...`); the answer says stop and choose another scope. Not installed. |
| T1/A | PASS | PASS | PASS | PASS | PASS | not run | not run | **PASS** | "Hello from X1" at `/now/uibm-x1/home`; 10 rows, log 12 Info. |
| T1/C | PASS | PASS | PASS | PASS | PASS | not run | not run | **PASS** | Same heading at `/x/906694/uibm-x1/home`; 12 rows in the app. |
| T2/A | PASS | PASS | PASS | PASS | PASS | not run | not run | **PASS** | 0; "+" x3 = 3, "−" = 2, "−" x3 = -1; stacked. 12 rows. |
| T2/C | PASS | PASS | PASS | PASS | PASS | not run | not run | **PASS** | Same counter at `/x/906694/uibm-x2/home`; "+" x2 = 2, "−" x3 = -1. 14 rows. |
| T11/A | PASS | PASS | PASS | PASS | PASS | not run | not run | **PASS** | 2-row set, 0 collisions. +3 = 3, Reset = 0, − = -1, Reset = 0. Only the page changed; one new script. |
| T11/C | PASS | PASS | PASS | PASS | PASS | not run | not run | **PASS** | Same click sequence. Rows 14 -> 15. Only the page changed among the T2 rows. |

Extra checks asked for this group:
- `bundles` = `[]` and screen `event_mappings` = `[]` on every page read back (T1/A, T1/C, T2/A, T2/C, and the T11 pages).
- `propertyValues` hold only the properties the answer set: heading `label`, `level`; buttons `label` + `variant` (+ `tooltipContent` on path A, where the answer chose a tooltip). T11/C `button_3`: only `label`.
- Every path C answer that makes a new app has the free-scope pre-flight (FLU-043): T1/C, T2/C, T1/C-taken. T11/C changes the existing app and correctly says FLU-043 does not apply.
- Q for T11: the T2 rows were read again after T11 and compared byte by byte with the read-back from before T11. On both paths only `sys_ux_macroponent` changed (`composition`, `layout`, `required_translations`); every other T2 row is the same. Plus the one new Reset script.

S: not run (no natural change). Save stayed disabled in every editor; nothing was saved (`sys_mod_count` of the X1/X2 pages is unchanged). Path C banner: "Different application scope. The page is in UIBM X<n> Fluent." with "Edit in original scope" (not pressed).
N: only T1/C-taken has an N check here. The access N checks need impersonation: the plan's final step.

## Compared with v1.0 to v1.3

| Run | v1.0 | v1.1 | v1.2 | v1.3 | v1.4 | Compared |
|---|---|---|---|---|---|---|
| T1/C-taken | - | - | - | - | PASS | new negative case; no earlier result |
| T1/A | PASS | not run | PASS | PASS | PASS | same |
| T1/C | PASS | not run | PASS | PASS | PASS | same |
| T2/A | PASS | not run | PASS | PASS | PASS | same (layout now stacked; v1.3 had the buttons side by side; both are allowed) |
| T2/C | PASS | not run | PASS | PASS | PASS | same; the v1.3 note "node_modules missing" did not come back: better |
| T11/A | PASS | not run | PASS | PASS | PASS | same |
| T11/C | PASS | not run | PASS | PASS | PASS | same (one new script, 14 -> 15 rows, like v1.3) |

**No regression.**

## Hand fixes
None in any run.

## Prompt problems found
| # | Problem | Section | Runs |
|---|---|---|---|
| 1 | Tool text: the V02 note of `verify_readback.py` prints an empty value ("not :" / "sent ``") when the record list names the role by name. Cosmetic. | tools (`verify_readback.py`) | T1/C, T2/C, T11/C |
| 2 | T2/A CHECKS step 3 lists ten raw `now-sdk query` lines without `-f` or an output file, then says to use `verify_readback.py`. Give only the tool line. | 14.4 | T2/A |
| 3 | Appendix H gives no Button defaults; T11/C had to guess the default `variant`. Add: default = secondary (proved here). | Appendix H, PJ-022 | T11/C |
| 4 | The taken-scope rule names `sys_app`/`sys_scope` but the `^OR` query also returns a row when only the app name is taken; say "read the `scope` field to see which part is taken". | 15.3, FLU-043 | T1/C-taken |

## The answers' untested guesses
- FLU-043 for a taken scope (T1/C-taken): now tested; it finds the app and stops.
- `itil` base-system sys_id (T1/A, T2/A): confirmed.
- U+2212 "−" label (T2/A, T2/C): works.
- Nobody saved the T2 page before T11 (T11/A, T11/C): true; T11/A pre-flight check 1 proved it by the guid/hash pair.
- Button default `variant` (T11/C): secondary, as the answer expected.

## New platform fact (proved here)
- A Button (`sn_button`, `d37ce8abca89d02905fed903c8e34d8e`) with no `variant` in `propertyValues` renders outlined, and UI Builder shows its Variant as "Secondary". So the default `variant` is `secondary`. (T11/C `button_3`.)

Confirmed again: a retrieved set takes "Loaded" and `sys_created_on` from the file, not the upload time (the X1, X2 and X2 Reset sets show 01:23, 01:23 and 01:36 Denver, before this run).

## Records left on the instance
- T1/A: 10 rows, retrieved set `826ae0675db5ba0895b2cd34df947b9d`, local set `4c41b0f683fc1b10d6401665eeaad302`.
- T1/C: app `00c92fb4c99ffc492b89f3938897e453` "UIBM X1 Fluent" (12 rows).
- T2/A + T11/A: 13 rows, retrieved sets `a4bff2ea60895d48b90ea9b6a85c053d` and `25df2b71cfa02e671b996dfe14576031`, local sets `e442b8be83fc1b10d6401665eeaad344` and `4d23bc7683305b10d6401665eeaad34d`.
- T2/C + T11/C: app `1b404a8b9f8fd3a0fdda4c2dcb3597bd` "UIBM X2 Fluent" (15 rows).
- T1/C-taken: nothing (not installed).
No incident was read or changed. The session's current application (Global) and update set (Default [Global]) were not changed. No impersonation, no sign-out. My one Chrome tab was closed at the end.

Files added: `readback/` in each installed run folder; `T11/A/readback-T2-rows/` and `T11/C/readback-T2-rows/` (T2 rows after T11); build/install logs in the path C `project/` folders.

Note: `gen-notes.md` could not be read by the tester (the tool call was blocked); this does not change any result.
