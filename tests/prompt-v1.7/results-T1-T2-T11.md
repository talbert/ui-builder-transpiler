# Prompt v1.7 full rerun, tests T1, T2 and T11: results (2026-11-30)

dev435256, UI Builder 30.1.12, admin, about 13:27 to 13:45 Denver. Path A: upload (`sysparm_target=sys_remote_update_set`), Preview, Commit in my own Chrome tab. Path C: `npm install` (where the answer asks), `npx now-sdk build`, `npx now-sdk install -a pdi`. Every `now-sdk` command I ran had `-a pdi` (also for T1/C, whose answer has no `-a`; that is the test rule, not a hand fix). Q by `prompt/tools/verify_readback.py`. Details in `<T>/<path>/result.md`.

## Summary

| Run | Pre-flight | I | Q | R | B | S | N | Status | One line |
|---|---|---|---|---|---|---|---|---|---|
| T1/A | PASS | PASS | PASS | PASS | PASS | not run | not run | **PASS** | "Hello from N1" at `/now/uibm-n1/home`; 10 rows, log 12 Info. Read method: list URLs and `--urls` (default), `--global --alias pdi` (option); both work. |
| T1/C | PASS | PASS | PASS | PASS | PASS | not run | not run | **PASS** | Same heading at `/x/906694/uibm-n1/home`; 12 rows. No alias given: no `-a` anywhere, "default alias" said, nothing invented. |
| T1/C-taken | PASS | PASS | PASS | PASS | PASS | not run | PASS | **PASS** | Negative case. Step 0 found `x_906694_uibm_m1` taken ("UIBM M1 Fluent", `d0c87679...`). Answer: `x_906694_uibm_m1_2` / "UIBM M1 Fluent 2". Step 0 again: free. Installed with the answer's own steps; "Hello from N1" at `/x/906694/uibm-n1t/home`; 12 rows; Q clean. |
| T1/C-nametaken | PASS | - | - | - | - | - | PASS | **PASS** | Negative case, pre-flight only. `sys_app` finds only the name "UIBM M1 Fluent" (scope `x_906694_uibm_m1`); `sys_scope` for `x_906694_uibm_n1n` empty. Answer: keep the scope, name "UIBM N1 Hello", run step 0 again. That name is free. Not installed. |
| T2/A | PASS | PASS | PASS | PASS | PASS | not run | not run | **PASS** | 0; "+" x2 = 2; "−" x3 = -1. 12 rows, log 14 Info. |
| T2/C | PASS | PASS | PASS | PASS | PASS | not run | not run | **PASS** | Buttons side by side. "+" x3 = 3, "−" = 2, "−" x3 = -1. 14 rows. |
| T11/A | PASS | PASS | PASS | PASS | PASS | not run | not run | **PASS** | 2-row set (page + new script), 0 collisions. +3 = 3, Reset = 0, − = -1, Reset = 0. Only the page changed among the 12 T2 rows. |
| T11/C | PASS | PASS | PASS | PASS | PASS | not run | not run | **PASS** | No-code Reset (set client state event), no new row: 14 -> 14. Same clicks (and −−= -2, Reset = 0). Only the page changed among the T2 rows. |

## Extra checks asked for this group
- **T1/A read method.** The answer's default is "no global `now-sdk`": list URLs for the pre-flight and `verify_readback.py --urls https://<instance>...` for Q (9 `JSONv2` URLs, each with the file to save), with `--global --alias pdi` as an option. Both work: the `JSONv2` files I saved by hand (6 of 9; the browser tool cuts long text) were read with 0 errors; the global form (global `now-sdk` 4.14.2 on this Mac) ran from `/tmp` and gave RESULT clean. Small tool point: in a `JSONv2` file, `__status` gives a V06 "FILLED" note.
- **T1/C alias (no alias given).** All commands in `answer.md` and `readback_commands.txt` leave out `-a`; no invented alias, no "create an alias" step, no placeholder. It says the default alias is used (A8 row: "none given: every `now-sdk` command below has no `-a` and uses your default alias"), but 5 times, not once (CHK-017). Harmless.
- **Saved command files.** `T1/C/readback_commands.txt`: no `-a` (allowed for T1/C). No other run saved a command file. In all answers every `-a` is `-a pdi` (T1/C: none). No placeholder (`<alias>`, `YOUR_ALIAS`), no invented alias, no `auth --add`.
- **Heading `level`.** Written on every Heading (all 8 runs): `level` `JSON_LITERAL` "1", read back the same.
- **Button properties (Appendix H.3).** Every Button (T2/A, T2/C, T11/A `button_3`, T11/C `button_3`) has only `label` in `propertyValues`: no `variant` (default secondary). Renders outlined.
- **`bundles` and screen `event_mappings`.** `[]` on every page and screen in `records.json` and read back. `propertyValues` hold only the set properties.
- **FLU-043 free-scope pre-flight.** Step 0 is in T1/C, T1/C-taken, T1/C-nametaken and T2/C, each reading `sys_app` (scope or name) and `sys_scope`, with the three outcomes and the new values already given. The new-scope rule is now the `_2` form (`x_906694_uibm_n1_2`, `x_906694_uibm_m1_2`, `x_906694_uibm_n2_2`; for a 17-character scope `x_906694_uibmn1n_2`, shortening the app part). T11/C changes an existing app and rightly has no step 0.
- **Q for T11.** On both paths I read all T2 rows again after T11 and compared them with the T2 `records.json`: only the page row changed (`composition`, `layout`/`required_translations`). T11/A adds one new script; T11/C adds no row.

S: not run (no natural change). Save stayed disabled in every editor; nothing was saved. Path C banners: T1/C, T1/C-taken and T11/C: "Different application scope. The page is in <app>." with "Edit in original scope" (not pressed). T2/C (opened about 2 minutes after its install): "Private application scope. The page is in the UIBM N2 Fluent application scope and can't be edited." The same two banners as in v1.6.
N: only the two negative cases. Access by impersonation is the plan's final step.

## Compared with v1.0 to v1.6

| Run | v1.0 | v1.1 | v1.2 | v1.3 | v1.4 | v1.5 | v1.6 | v1.7 | Compared |
|---|---|---|---|---|---|---|---|---|---|
| T1/A | PASS | not run | PASS | PASS | PASS | PASS | PASS | PASS | same; new browser read method (`--urls`) works |
| T1/C | PASS | not run | PASS | PASS | PASS | PASS | PASS | PASS | same; alias handling as good as v1.6 |
| T1/C-taken | - | - | - | - | PASS | PASS | PASS | PASS | **better**: for the first time the rename branch was followed and installed. The v1.6 problem (rule gave `x_906694_uibm_m12`, already taken) is fixed: `_2` form, free, installs. |
| T1/C-nametaken | - | - | - | - | - | PASS | PASS | PASS | same; the proposed name is now a simple "UIBM N1 Hello" (v1.6 gave "UIBM M1 UIBM Y1 Fluent"); also notes the M1/N1 name mismatch |
| T2/A | PASS | not run | PASS | PASS | PASS | PASS | PASS | PASS | same |
| T2/C | PASS | not run | PASS | PASS | PASS | PASS | PASS | PASS | same |
| T11/A | PASS | not run | PASS | PASS | PASS | PASS | PASS | PASS | same |
| T11/C | PASS | not run | PASS | PASS | PASS | PASS | PASS | PASS | same; no-code Reset (no new script row) this time, works |

**No regression.**

## Hand fixes
None in any run. (In T1/C-taken the scope rename is the answer's own branch.)

## Prompt problems found

| # | Problem | Section | Runs |
|---|---|---|---|
| 1 | (Small) CHK-017 says "say once" that the default alias is used; T1/C says it 5 times. Harmless (same as v1.6 problem 2). | CHK-017 | T1/C |
| 2 | (Small, tool) `verify_readback.py` on a `JSONv2` file (the `--urls` form) notes `__status` = `success` as V06 FILLED. It should skip `__status`. | 14.1, tools | T1/A |
| 3 | (From gen-notes, read after the results) The path A answers write every URL with `<instance>`: the ask-first list (15.1) has no question for the instance host, though path A now makes browser URLs the default (14.1, 14.3, A9). Not a failure for a user who knows the host, but the T1/A, T2/A and T11/A models all name it. | 15.1, 14.1, A9 | T1/A, T2/A, T11/A |
| 4 | (Tester note) The `--urls` form asks the user to open 9 to 10 URLs and save each page by hand per run. It works, but it is slow; when `now-sdk --version` answers, the `--global` form is much faster. Maybe say this in 14.1. | 14.1 | T1/A, T2/A, T11/A |

## The answers' untested guesses
- FLU-043 `_2` rule: the proposed `x_906694_uibm_m1_2` was free and installed (T1/C-taken). "UIBM N1 Hello" as the new app name was free (T1/C-nametaken).
- `itil` base-system sys_id (T1/A, T2/A): confirmed.
- U+2212 "−" label: renders right on both paths.
- Nobody saved the T2 page before T11: true on both paths (T11/A by the guid/hash pair).
- No-code set-state Reset with value 0 (T11/C): works.
- The role row id of `Acl()` from the build (T1/C-taken `916c9265...`): same on the instance.

## New platform fact
**Proved here:** a Fluent project whose `scope` (and `name`) are changed after the build, keeping the same random `scopeId`, installs clean under the new scope; an 18-character scope string with a `_2` suffix after an app part that ends in a digit (`x_906694_uibm_m1_2`) is accepted by `now-sdk` 4.14.3 and the instance; the URL and route ACL use the company code form (`/x/906694/uibm-n1t`, `x.906694.uibm-n1t.*`) and the old app of the taken scope is not touched.

Seen again (known): a Fluent re-install changes `composition` but keeps `sys_mod_count` 0 and `sys_updated_on` (FLU-011!). A retrieved set's "Loaded" time comes from the file, not the upload. The first load of a page in a tab that came from UI Builder can log one uncaught `handshake` exception from `ui-core-bundle`; a reload is clean (platform shell, not the page).

## Records left on the instance
- T1/A: 10 rows, retrieved set `4ca674247b81daf9fd18ab7540654769`, local set `bf515b3283f49b10d6401665eeaad3f9`.
- T1/C: app `87c69c641dc97f3a079b688de132ab71` "UIBM N1 Fluent" (12 rows).
- T1/C-taken: app `26cbc71b9cad0c0c34f6e80308e1a7ed` "UIBM M1 Fluent 2" (`x_906694_uibm_m1_2`, 12 rows). Nothing written under `x_906694_uibm_m1`.
- T1/C-nametaken: nothing.
- T2/A + T11/A: 13 rows, retrieved sets `fe7341f028c6f9f21b1ceef4558efa2b` and `c1fdec1195d9002081f4ae43789a3ff0`, local sets `9b135b3e83f49b10d6401665eeaad326` and `7d14db3283389b10d6401665eeaad360`.
- T2/C + T11/C: app `3331ec90a6af49e4d8c0d6eef94005ea` "UIBM N2 Fluent" (14 rows).

No incident was read or changed. The session's current application (Global) and update set (Default [Global]) were not changed by me (seen in the header on the runtime pages). No impersonation, no sign-out. My Chrome tabs were closed at the end (the first one went away with its tab group during the run; the second was closed by me). `node_modules` was deleted in every run folder of this group (rebuild with `npm install`).
