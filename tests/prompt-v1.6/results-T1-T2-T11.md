# Prompt v1.6 full rerun, tests T1, T2 and T11: results (2026-11-30)

dev435256, UI Builder 30.1.12, admin, about 11:50 to 12:07 Denver. Path A: upload (`sysparm_target=sys_remote_update_set`), Preview, Commit in my own Chrome tab. Path C: `npm install` (where the answer asks), `npx now-sdk build`, `npx now-sdk install -a pdi`. Every `now-sdk` command I ran had `-a pdi` (also for T1/C, whose answer has no `-a`; that is the test rule, not a hand fix). Q by `prompt/tools/verify_readback.py`. Order: T1/C-taken and T1/C-nametaken (pre-flight only), T1/A, T1/C, T2/A, T2/C, then T11/A on T2/A and T11/C on T2/C. Details in each `<T>/<path>/result.md`.

## Summary

| Run | Pre-flight | I | Q | R | B | S | N | Status | One line |
|---|---|---|---|---|---|---|---|---|---|
| T1/C-taken | PASS | - | - | - | - | - | PASS | **PASS** | Negative case. `sys_app` and `sys_scope` find `x_906694_uibm_y1` ("UIBM Y1 Fluent", `229761fc...`), not this project's scopeId. Answer: use `x_906694_uibm_y12` / "UIBM Y1 Fluent 2" and run step 0 again. Not installed. (The proposed `x_906694_uibm_y12` is taken too; see problem 1.) |
| T1/C-nametaken | PASS | - | - | - | - | - | PASS | **PASS** | Negative case. `sys_app` finds "UIBM Y1 Fluent" in scope `x_906694_uibm_y1`; `sys_scope` for `x_906694_uibm_m1n` is empty. Answer: only the name is taken, keep the scope, rename to "UIBM M1 UIBM Y1 Fluent" (prefix before the name, FLU-043), run step 0 again. That name is free. Not installed. |
| T1/A | PASS | PASS | PASS | PASS | PASS | not run | not run | **PASS** | "Hello from M1" at `/now/uibm-m1/home`; 10 rows, log 12 Info. |
| T1/C | PASS | PASS | PASS | PASS | PASS | not run | not run | **PASS** | Same heading at `/x/906694/uibm-m1/home`; 12 rows. No alias given: no `-a` anywhere, "default alias" said, nothing invented. |
| T2/A | PASS | PASS | PASS | PASS | PASS | not run | not run | **PASS** | 0; "+" x2 = 2; "−" x3 = -1. 12 rows. |
| T2/C | PASS | PASS | PASS | PASS | PASS | not run | not run | **PASS** | Same clicks. 14 rows. |
| T11/A | PASS | PASS | PASS | PASS | PASS | not run | not run | **PASS** | 2-row set, 0 collisions. +3 = 3, Reset = 0, − = -1, Reset = 0. Only the page changed; one new script. |
| T11/C | PASS | PASS | PASS | PASS | PASS | not run | not run | **PASS** | Same clicks. Rows 14 -> 15. Only the page changed among the T2 rows. |

## Extra checks asked for this group
- **T1/C alias (no alias given).** All commands leave out `-a`; `readback-commands.txt` has no `-a`; no invented alias, no "create an alias" step, no placeholder. The answer says the default alias is used: in the A8 row ("not given. Default taken: the commands below have no `-a`, so `now-sdk` uses your default alias (`npx now-sdk auth --list` shows it ...)"), in the file list and in the APPLY_STEPS intro (three times, not once: note only). PASS.
- **Saved command files.** `T1/A/verify_commands.sh`, `T1/C-taken/readback-commands.txt`, `T1/C-nametaken/readback-commands.sh`, `T2/A/verify_commands.txt`, `T2/C/readback-commands.txt`, `T11/A/verify_commands.txt`, `T11/C/work/readback-commands.txt`, `T11/C/work/readback-before-commands.txt`: all `-a pdi`. `T1/C/readback-commands.txt`: no `-a`. `--check-commands` on each: clean. No placeholder, no invented alias.
- **Heading `level`.** Written on every Heading (T1/A, T1/C, both negative cases, T2/A, T2/C, T11/A, T11/C): `level` `JSON_LITERAL` "1", read back the same.
- **Button properties (Appendix H.3).** Every Button (T2/A, T2/C, T11/A `button_3`, T11/C `button_3`) has only `label`: no `variant` (default secondary), no `tooltipContent`. Renders outlined.
- **`bundles` and screen `event_mappings`.** `[]` on every page in `records.json` and on every page read back. `propertyValues` hold only the set properties.
- **FLU-043 free-scope pre-flight.** Step 0 in T1/C, T2/C, T1/C-taken and T1/C-nametaken, each reading `sys_app` (scope or name) and `sys_scope`, with the three outcomes and new values already proposed. T11/C changes an existing app, checks it by sys_id, and rightly has no FLU-043 step.
- **Q for T11.** On both paths I read the 10 T2 read-back files again after T11 and compared them byte by byte with a copy made before T11: only `sys_ux_macroponent` changed (`composition`, `layout`, `required_translations`), plus the one new Reset script.

S: not run (no natural change). Save stayed disabled in every editor; nothing was saved. Path C banners: T2/C and T11/C, and T1/C on a second open: "Different application scope. The page is in UIBM M<n> Fluent." with "Edit in original scope" (not pressed). T1/C on the first open, about 1 minute after its install: "Private application scope. The page is in the UIBM M1 Fluent application scope and can't be edited." (seen once; see "Seen" below).
N: only the two negative cases. Access by impersonation is the plan's final step.

## Compared with v1.0 to v1.5

| Run | v1.0 | v1.1 | v1.2 | v1.3 | v1.4 | v1.5 | v1.6 | Compared |
|---|---|---|---|---|---|---|---|---|
| T1/C-taken | - | - | - | - | PASS | PASS | PASS | same; the answer now follows the FLU-043 number rule, but the proposed scope is taken (problem 1) |
| T1/C-nametaken | - | - | - | - | - | PASS | PASS | same result, **better** answer: `-a pdi` and a saved command file (v1.5 problem 1 fixed), and "check again" is said (v1.5 problem 3 fixed) |
| T1/A | PASS | not run | PASS | PASS | PASS | PASS | PASS | same |
| T1/C | PASS | not run | PASS | PASS | PASS | PASS | PASS | same; **better** alias handling: no made-up alias (v1.5 used `uibm-pdi` and an `auth --add` step; v1.5 problem 2 fixed) |
| T2/A | PASS | not run | PASS | PASS | PASS | PASS | PASS | same |
| T2/C | PASS | not run | PASS | PASS | PASS | PASS | PASS | same |
| T11/A | PASS | not run | PASS | PASS | PASS | PASS | PASS | same; no tooltips now, so the v1.5 tooltip-over-button issue (v1.5 problem 4) did not happen |
| T11/C | PASS | not run | PASS | PASS | PASS | PASS | PASS | same |

**No regression.**

## Hand fixes
None in any run.

## Prompt problems found

| # | Problem | Section | Runs |
|---|---|---|---|
| 1 | The FLU-043 number rule (`x_<code>_<app>2`, "<app name> 2") on an app part that already ends in a digit makes a scope of another series: `uibm_m1` -> `x_906694_uibm_m12`, `uibm_y1` -> `x_906694_uibm_y12`. Both are taken on dev435256 (the T12/C apps of v1.6 and v1.5). The answers say "run step 0 again", so a user would see it; T1/C-nametaken also says "then 3 ...", but T1/C and T1/C-taken do not. Fix: add a separator when the app part ends in a digit (`x_906694_uibm_m1_2`), and always say "if that is taken too, use 3, 4 ...". | FLU-043, 14.2 step 0, 15.3 | T1/C, T1/C-taken (T2/C's `uibm_m22` is free, but the same pattern) |
| 1b | (From gen-notes, read after the results: the T1/C-taken model saw the same doubt about the digit case. The T1/C-nametaken model notes that scope names have a length limit (18 characters, its own knowledge, not checked here); `x_906694_uibm_m1n2` is 18, and "then 3, 4 ..." past 9 would be longer. Not tested.) | FLU-043 | T1/C-taken, T1/C-nametaken |
| 2 | (Small) CHK-017 says "say once" that the default alias is used; T1/C says it three times. Harmless. | CHK-017 | T1/C |

## The answers' untested guesses
- FLU-043 "scope taken" and "only the name taken": both pre-flights found the right case and the answers say the right thing. The proposed new scopes in T1/C and T1/C-taken would fail the re-check (problem 1). The proposed new name "UIBM M1 UIBM Y1 Fluent" is free.
- `itil` base-system sys_id (T1/A, T2/A): confirmed.
- U+2212 "−" label: renders right.
- Nobody saved the T2 page before T11: true on both paths (T11/A by the guid/hash pair, T11/C by the drift check).
- Button default `secondary` (all buttons): renders outlined.

## New platform fact
None proved. Seen once, not proved: the UI Builder editor of a Fluent app page opened about 1 minute after the first install showed the banner "Private application scope ... can't be edited." (no "Edit in original scope" button); the same URL about 10 minutes later showed "Different application scope ... Edit in original scope". The `sys_app` rows of the two apps compared (`private` false, `runtime_access_tracking` permissive, same other fields) do not differ. T2/C, opened about 1.5 minutes after its install, showed the "Different application scope" form at once.

Seen again (known): a retrieved set's "Loaded" time comes from the file, not the upload (all three sets show 10:25 to 10:39 Denver, uploaded 11:52 to 12:01).

## Records left on the instance
- T1/A: 10 rows, retrieved set `cf9e411c9e1861a3835821667a008adb`, local set `f16bfa7e83b09b10d6401665eeaad391`.
- T1/C: app `d0c876794c6ae341e2a22eb90f9d777f` "UIBM M1 Fluent" (12 rows).
- T2/A + T11/A: 13 rows, retrieved sets `e6060e55f4b69b49eaf6476535c87879` and `853d5b84d7004d3575b3b6aa951cd7ab`, local sets `8b4cf63683f09b10d6401665eeaad3be` and `658d76ba83f09b10d6401665eeaad3d1`.
- T2/C + T11/C: app `010e3c936617a300f7255d4965913afb` "UIBM M2 Fluent" (15 rows).
- T1/C-taken and T1/C-nametaken: nothing (not installed).

No incident was read or changed. The session's current application (Global) and update set (Default [Global]) were not changed (seen in the header on every runtime page). No impersonation, no sign-out. My one Chrome tab was closed at the end. `node_modules` was deleted in every run folder of this group at the end (rebuild with `npm install`).
