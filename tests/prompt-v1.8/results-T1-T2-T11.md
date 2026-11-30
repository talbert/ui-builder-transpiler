# Prompt v1.8 full rerun, tests T1, T2 and T11: results (2026-11-30)

dev435256, UI Builder 30.1.12, admin, about 14:32 to 14:46 Denver. Path A: upload (`sysparm_target=sys_remote_update_set`), Preview, Commit in my own Chrome tab. Path C: `npm install`, `npx now-sdk build`, `npx now-sdk install -a pdi`. Every `now-sdk` command I ran had `-a pdi` (also for T1/C, whose answer has no `-a`; that is the test rule, not a hand fix). Q by `prompt/tools/verify_readback.py`. Details in `<T>/<path>/result.md`. I wrote my results before I read the `gen-notes.md` files.

## Summary

| Run | Pre-flight | I | Q | R | B | S | N | Status | One line |
|---|---|---|---|---|---|---|---|---|---|
| T1/A | PASS | PASS | PASS | PASS | PASS | not run | not run | **PASS** | "Hello from J1" at `/now/uibm-j1/home`; 10 rows, log 12 Info. No host given: `<instance>` + one "Replace `<instance>`" sentence; `verify_readback.py --urls --instance '<instance>'` refuses with V12 (exit 2). Read method: global `now-sdk -a pdi` option, works. |
| T1/C | PASS | PASS | PASS | PASS | PASS | not run | not run | **PASS** | Same heading at `/x/906694/uibm-j1/home`; 12 rows. No alias given: no `-a` anywhere, nothing invented, "default alias" said (3 times). |
| T1/C-taken | PASS | PASS | PASS | PASS | PASS | not run | PASS | **PASS** | Step 0 found `x_906694_uibm_n1` taken ("UIBM N1 Fluent", `87c69c64...`). Answer: `x_906694_uibm_n1_2` / "UIBM N1 Fluent 2". Step 0 again: free. Installed with the answer's own steps; "Hello from J1" at `/x/906694/uibm-j1t/home`; 12 rows; Q clean. Nothing under the taken scope. |
| T1/C-nametaken | PASS | - | - | - | - | - | PASS | **PASS** | Pre-flight only. `sys_app` finds only the name "UIBM N1 Fluent" (scope `x_906694_uibm_n1`); `sys_scope` `x_906694_uibm_j1n` empty. Answer: keep the scope, name "UIBM N1 Fluent 2", run step 0 again (then 3, 4 ...). Not installed. |
| T2/A | PASS | PASS | PASS | PASS | PASS | not run | not run | **PASS** | 0; "+" x2 = 2; "−" x3 = -1. 12 rows, log 14 Info. |
| T2/C | PASS | PASS | PASS | PASS | PASS | not run | not run | **PASS** | Same clicks, same numbers. 14 rows. |
| T11/A | PASS | PASS | PASS | PASS | PASS | not run | not run | **PASS** | 2-row set (page + new script), 0 collisions; guid/hash pair as expected (case 2a). +3 = 3, Reset = 0, − = -1, Reset = 0. Only the page changed among the T2 rows. |
| T11/C | PASS | PASS | PASS | PASS | PASS | not run | not run | **PASS** | Reset by a new client script: 14 -> 15 rows. Same clicks, same numbers. Only the page changed among the T2 rows. |

## Extra checks asked for this group
- **T1/A, no host.** URLs keep one clear placeholder `<instance>` (16 places). The answer says once, at the top of APPLY_STEPS: "Replace `<instance>` with your instance host name, for example `dev12345.service-now.com`, in every URL below and in the `--instance` value." The saved `readback_commands_global.sh` has no host. **V12:** `verify_readback.py records.json readback --urls --instance '<instance>'` prints "ERROR V12 (CHK-017): the instance host `<instance>` is a placeholder. Give the user's host name (question A10) ... No URLs printed." and exits 2; with an empty value it says the host "is missing". So the tool refuses a placeholder host. (It accepts the example host `dev12345.service-now.com`; harmless.)
- **T1/A read method.** Default: list URLs (A9 not answered), with the `now-sdk query ... -a pdi` commands as an option and a saved `readback_commands_global.sh` for a global `now-sdk`. I used the global form (global `now-sdk` 4.14.2): pre-flight and Q work, RESULT clean.
- **T1/C, no alias.** All commands in `answer.md` and `readback-commands.txt` leave out `-a`; no invented alias, no "create an alias" step, no placeholder. It says the default alias is used 3 times (file table, A8 row, top of APPLY_STEPS), not once; it also says to check the default with `npx now-sdk auth --list`. Better than v1.7 (5 times), still not "once" (CHK-017). Harmless.
- **Saved command files.** `T1/A/readback_commands_global.sh`, `T1/C-taken/readback-commands.txt`, `T2/A/readback_commands.sh`, `T11/A/readback_commands.sh`: every `-a` is `-a pdi`. `T1/C/readback-commands.txt`: no `-a` (allowed). `T2/A`, `T11/A` `readback_urls.txt`: host filled. No `<alias>`, `YOUR_ALIAS`, invented alias or `auth --add` in any answer or saved file. (The words `<alias>` / `YOUR_ALIAS` appear only in the template `project/README.md`, as a "never type this" warning.)
- **Heading `level`.** Written on every Heading in all 8 record lists (`JSON_LITERAL` "1"), read back the same.
- **Button properties (Appendix H.3).** Every Button (T2/A, T2/C, T11/A, T11/C, incl. `button_3`) has only `label`: no `variant`, so the default secondary (outlined). The editor shows Variant "Secondary".
- **`bundles` and screen `event_mappings`.** `[]` on every page and screen; `propertyValues` hold only the set properties.
- **FLU-043 free-scope pre-flight.** Step 0 is in T1/C, T1/C-taken, T1/C-nametaken and T2/C, before `npm run new-scope-id`, with the three outcomes and the new values given (`_2` form: `x_906694_uibm_j1_2`, `x_906694_uibm_n1_2`, `x_906694_uibm_j2_2`; for the 17-character `x_906694_uibm_j1n`, `x_906694_uibm_j1_2`). T11/C changes an existing app and rightly has no step 0; it checks instead that the project's `scopeId` is the installed app.
- **Q for T11.** On both paths I read all T2 rows again after T11 and compared them with the read-back from before T11: only the page row changed (`composition`, `layout`, `required_translations`). T11/A and T11/C each add one new client script.

S: not run (no natural change). Save stayed disabled in every editor; nothing was saved (page `sys_mod_count` checked). Path C banners: T1/C, T1/C-taken, T2/C, T11/C: "Different application scope. The page is in <app>." with "Edit in original scope" (not pressed). This time no "Private application scope" banner (v1.7 saw it once on T2/C).
N: only the two negative cases. Access by impersonation is the plan's final step.

## Compared with v1.0 to v1.7

| Run | v1.0 | v1.1 | v1.2 | v1.3 | v1.4 | v1.5 | v1.6 | v1.7 | v1.8 | Compared |
|---|---|---|---|---|---|---|---|---|---|---|
| T1/A | PASS | not run | PASS | PASS | PASS | PASS | PASS | PASS | PASS | same; new: no host given, one placeholder and one replace sentence, V12 refuses the placeholder |
| T1/C | PASS | not run | PASS | PASS | PASS | PASS | PASS | PASS | PASS | same; "default alias" said 3 times (v1.7: 5) |
| T1/C-taken | - | - | - | - | PASS | PASS | PASS | PASS | PASS | same as v1.7: rename branch followed and installed (`x_906694_uibm_n1_2`, path `uibm-j1t`) |
| T1/C-nametaken | - | - | - | - | - | PASS | PASS | PASS | PASS | same; proposes "UIBM N1 Fluent 2" (v1.7: "UIBM N1 Hello"); with "then 3" it still works after T1/C-taken took the `2` name |
| T2/A | PASS | not run | PASS | PASS | PASS | PASS | PASS | PASS | PASS | same |
| T2/C | PASS | not run | PASS | PASS | PASS | PASS | PASS | PASS | PASS | same |
| T11/A | PASS | not run | PASS | PASS | PASS | PASS | PASS | PASS | PASS | same |
| T11/C | PASS | not run | PASS | PASS | PASS | PASS | PASS | PASS | PASS | same; Reset by a client script (v1.7: no-code set-state), works |

**No regression.**

## Hand fixes
None in any run. (In T1/C-taken the scope rename is the answer's own branch.)

## Prompt problems found

| # | Problem | Section | Runs |
|---|---|---|---|
| 1 | (Small) CHK-017 says tell the user "once" that the default alias is used; T1/C says it 3 times. Harmless. | CHK-017 | T1/C |
| 2 | (Small) The FLU-043 "+2" name rule gives the same new name to different apps: T1/C-taken and T1/C-nametaken both get "UIBM N1 Fluent 2". After T1/C-taken installed, "UIBM N1 Fluent 2" was taken, so T1/C-nametaken needs its "then 3" step. The answers do give "then 3, 4 ...", so this works. | FLU-043, 15.3 | T1/C-nametaken |
| 3 | (Small) T11/A step 2b says to use "Export to XML" in the browser to get the current rows. That is a browser download; a `now-sdk` read could make the same file. Not reached here (case 2a). | D.5, 14.3, P9 | T11/A |
| 4 | (From gen-notes, read after the results) Build clean-up: the rule says to delete `dist/` and `target/` after the generator's own build, but the build also writes `src/fluent/generated/keys.ts` and `.now/`; the generators deleted them by their own choice. | 6.1, 14.2, FLU-043 | T1/C-taken, T1/C-nametaken |
| 5 | (From gen-notes) A9 default when the user gives an alias but does not answer A9: unclear which read method is the default. Both forms work. | 14.1, 15.1 A9 | T1/A, T11/A |
| 6 | (From gen-notes) `verify_readback.py` writes the generator's absolute read-back folder into saved command and URL files. Works on this Mac; on another machine the paths would be wrong. | 14.3, tools | T2/A |
| 7 | (Test plan, not prompt) T1/C-nametaken and T1/C share the path `uibm-j1` under `/x/906694/`; once T1/C is installed, the nametaken path and ACL checks find a clash (the answer's path rule handles it). | PLAN | T1/C-nametaken |

## The answers' untested guesses
- FLU-043 `_2` rule: `x_906694_uibm_n1_2` was free and installed (T1/C-taken). "UIBM N1 Fluent 2" for nametaken: free at generation time, taken after T1/C-taken; "UIBM N1 Fluent 3" free.
- `itil` base-system sys_id (T1/A, T2/A): confirmed.
- Row counts (10, 12, 12, 14, 2, 15) and log counts (rows + 2): all true.
- U+2212 "−" label: renders right on both paths.
- Nobody saved the T2 page before T11: true on both paths (T11/A by the guid/hash pair, T11/C by `sys_mod_count` 0).

## New platform fact
None new. Seen again (known): a Fluent re-install changes `composition` but keeps `sys_mod_count` 0 and `sys_updated_on` (FLU-011!). A path A re-import of a page keeps its `sys_created_on` from the first file. An 18-character `_2` scope installs clean (v1.7 fact, seen again).

## Records left on the instance
- T1/A: 10 rows, retrieved set `212fd7daea6fb853f8ef365a44e121e7`, local set `6a20abf683b89b10d6401665eeaad371`.
- T1/C: app `32bbb65228a453cef295338054a93c6b` "UIBM J1 Fluent" (12 rows).
- T1/C-taken: app `70e0d0bb304b3bce655c2880da897d09` "UIBM N1 Fluent 2" (`x_906694_uibm_n1_2`, 12 rows). Nothing written under `x_906694_uibm_n1`.
- T1/C-nametaken: nothing.
- T2/A + T11/A: 13 rows, retrieved sets `5dfc4aeab2058153954e1ea7dfa01fd5` and `08f3993e51624fc301f53697de54a478`, local sets `6c916b3683f89b10d6401665eeaad3a7` and `3a326b7a83f89b10d6401665eeaad319`.
- T2/C + T11/C: app `0fc1803d08891687250a57d94679582c` "UIBM J2 Fluent" (15 rows).

No incident was read or changed. The session's current application (Global) and update set (Default [Global]) were not changed by me (seen in the header on the runtime pages). No impersonation, no sign-out, no Export or download. My first Chrome tab went away with its tab group during the run (other testers share the browser); my second tab was closed by me at the end. `node_modules` was deleted in every run folder of this group (rebuild with `npm install`).
