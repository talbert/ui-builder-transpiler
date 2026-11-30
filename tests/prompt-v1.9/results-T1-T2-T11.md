# Prompt v1.9 rerun, tests T1, T2 and T11: results (2026-11-30)

dev435256, UI Builder 30.1.12, admin, about 15:40 to 16:05 Denver. Path A: upload, Preview, Commit in my own Chrome tab. Path C: `npm install`, `npx now-sdk build`, `npx now-sdk install -a pdi`. Every `now-sdk` command ran with `-a pdi`. Q by `prompt/tools/verify_readback.py`. B by the editor URL (registry / route / screen), read-only, never saved. Details in each `<T>/<path>/result.md`.

## Summary

| Run | Pre-flight | I | Q | R | B | S | N | Status | One line |
|---|---|---|---|---|---|---|---|---|---|
| T1/A | PASS | PASS | PASS | PASS | PASS | not run | not run | **PASS** | "Hello from H1" shows. No host given: one `<instance>` placeholder, said once to replace; `verify_readback` refuses it (V12, exit 2). Read method: list URLs by default, global `now-sdk ... -a pdi` as option; I used the global form; it works. |
| T1/C | PASS | PASS | PASS | PASS | PASS | not run (banner "Private application scope") | not run | **PASS** | No alias given: no `-a` in any command, no invented alias, no "make an alias"; it says the default alias is used (three times, not once; harmless). |
| T1/C-taken | PASS (found `x_906694_uibm_j1` taken) | PASS | PASS | PASS | PASS | not run | PASS | **PASS** | Answer's branch gives `x_906694_uibm_j1_2` / "UIBM J1 Fluent 2"; re-check free; installed at `uibm-h1t`; heading shows. Nothing installed under `x_906694_uibm_j1`. |
| T1/C-nametaken | PASS (only the name taken) | n/a | n/a | n/a | n/a | n/a | PASS | **PASS** | Answer: keep scope `x_906694_uibm_h1n`, use "UIBM J1 Fluent 2", check again; then 3. "UIBM J1 Fluent 2" was now taken by my T1/C-taken app; "UIBM J1 Fluent 3" is free. Not installed. |
| T2/A | PASS | PASS | PASS | PASS | PASS | not run | not run | **PASS** | 0 → "+"×2 = 2 → "−"×3 = -1 → reload 0. U+2212 "−" label renders right. |
| T2/C | PASS | PASS | PASS | PASS | PASS | not run | not run | **PASS** | Same counter run at `/x/906694/uibm-h2/home`. |
| T11/A | PASS (page guid = T2 commit) | PASS | PASS | PASS | PASS | not run | not run | **PASS** | 2-row update set; +3 → 3, Reset → 0, − → -1, Reset → 0. The 11 other T2 rows unchanged; the old nodes unchanged. `update_guid_history` chain and `sys_created_on` kept. |
| T11/C | PASS | PASS | PASS | PASS | PASS | not run | not run | **PASS** | With the T2 `scopeId` and `keys.ts` put back (answer's step 2): 15 rows, one ACL role row, `keys.ts` gets only the new script. Same R sequence works. Other T2 rows unchanged. |

N (access by impersonation) is the plan's final step for the whole rerun; I did not impersonate.

## Shape checks asked for this group
- Heading `level` is written on every Heading (all 8 runs).
- Buttons: `propertyValues` hold only the set properties (`label`, and on path A `tooltipContent`), Appendix H.3; `variant` left at the default.
- Page `bundles` `[]` and screen `event_mappings` `[]` on every new page.
- Every path C answer for a new app has the free-scope pre-flight (FLU-043) with the scope-taken and name-taken branches. T11/C rightly has none (a change, FLU-041!).
- Saved command files: all hold `-a pdi`; T1/C has no `-a` and saved no command file. No placeholder alias and no invented alias anywhere.

## Compared with v1.0 to v1.8

| Run | v1.0 to v1.8 | v1.9 | Compare |
|---|---|---|---|
| T1/A | PASS in every version | PASS | same (V12 and the placeholder rule as in v1.8) |
| T1/C | PASS in every version | PASS | same (no-alias rule as in v1.6 to v1.8) |
| T1/C-taken | PASS since v1.4 (stop only until v1.6; rename and install since v1.7) | PASS | same as v1.7/v1.8 |
| T1/C-nametaken | PASS since v1.5 | PASS | same; the check-again step now really led to "3", because "2" was taken |
| T2/A, T2/C | PASS in every version | PASS | same |
| T11/A, T11/C | PASS in every version | PASS | same |

No regression.

## The answers' untested guesses and how they came out
- T2/A: a non-ASCII label (U+2212 "−") stored as a JSON escape: renders right at run time and in the editor.
- T11/A: second import with `update_guid_history` from `--previous` (`[TEST UIBT-00e, UIBT-113]`): no collision, the chain is kept, `sys_mod_count` 1, created date kept.
- T11/C: build without the T2 `keys.ts` (`[UNTESTED]`): not tested, because the keys file was there.
- T1/C-nametaken: the 18-character shortening (`x_906694_uib_h1n_2`) of its scope-taken branch: not tested (the branch did not apply).

## Hand fixes
None in any run.

## Prompt problems found
None that fail a run. Small points:
1. T1/C says "the commands use the default alias" three times; the plan asks for once. Harmless.
2. T1/C-nametaken: the path read returns `sys_scope` as a sys_id; adding `sys_scope.scope` to the fields would let the user judge `/now/` vs `/x/906694/` at once (Section 15.3 / ID-006!).
3. The T1/C-nametaken answer reuses path `uibm-h1` of T1/C; once T1/C is installed, its read 3 finds a clash (it says so correctly). Plan point, not a prompt point.

## Platform facts seen (not new)
- `sys_created_on` of a retrieved update set comes from the uploaded file, not the upload time (both H1 and H2 sets showed 22:18 UTC, the generation time).
- The editor banner for a Fluent app page can be "Private application scope" (T1/C) or "Different application scope ... Edit in original scope" (T1/C-taken, T2/C, T11/C). Same SDK, same admin. Not followed up.

## Records left on the instance
T1/A local set `5ca0333683bc9b10d6401665eeaad3e9`; T1/C app `947cf799457a8111adf73873e4c93717`; T1/C-taken app `8e9927f89bf565e74fb540e8012b86a1` (`x_906694_uibm_j1_2`); T2/A local set `5b723b3283fc9b10d6401665eeaad311`; T2/C app `4e01f4b3ba9f39a08a24e71f32d1341b`; T11/A local set `50933b3683fc9b10d6401665eeaad304`. No incident was touched. The session's current application and update set were not changed by me. All `node_modules` folders under these runs were removed. My Chrome tabs are closed.
