# Prompt v1.2: results of the construct tests (2026-11-29)

## Part 1: rerun of the one failed v1.1 run

| Run | Result | Note |
|---|---|---|
| T4/C (`tests/prompt-v1.2/T4/C`, scope `x_906694_uibm_r4`) | BLOCKED at pre-flight | The scope already belonged to an empty app from an older role test. The answer stopped, as the prompt says (FLU-041!). Build clean; no code outside `handler`. |
| T4/C2 (scope `x_906694_uibm_t4`, path `uibm-t4`) | **PASS** (I, Q, R, B, N) | Modal body shows the field and Save; Save made INC0010115 and showed its number; empty Save made no incident. S not run. |

New facts from part 1 (added to the monograph, chapters 5, 16 and 18):
1. The first cross-scope insert from an `x_` broker made 3 `sys_scope_privilege` rows, status allowed.
2. The editor banner for this Fluent app said "Private application scope ... can't be edited", with no "Edit in original scope" link, although `sys_scope.private` was false. (Part 2 showed that this banner varies.)
3. A broker that answers `ok: false` still fires `DATA_OP_SUCCEEDED`, so a close on that event closes the modal on a refusal too.

## Part 2: full rerun of T1 to T12 (names `UIBM V<n>`, about 18:55 to 19:53 Denver)

Plan: `PLAN.md`. Blind generation from prompt v1.2 only, then apply and check on dev435256. Details per group: `results-T1-T2-T11.md`, `results-T3.md`, `results-T4.md`, `results-T5.md`, `results-T6.md`, `results-T7-T8.md`, `results-T9.md`, `results-T10.md`, `results-T12.md`, `results-N.md`.

| Test | Path A | Path C | Against v1.0 / v1.1 |
|---|---|---|---|
| T1 Hello page | PASS | PASS | same |
| T2 Counter | PASS | PASS | same |
| T3 Incident list and detail | PASS | PASS | better than v1.0, same as v1.1 |
| T4 Create form in a modal | PASS (with N) | PASS (part 1, T4/C2) | better than v1.0 |
| T5 Responsive cards | PASS | PASS | better than v1.0, same as v1.1 |
| T6 Tabs and a sub-page | PASS | PASS | better than v1.0, same as v1.1 |
| T7 Workspace | PASS | PASS | same or better |
| T8 Form button | PASS (with N) | PASS (with N) | better than v1.0, same as v1.1 |
| T9 Theme for one experience | PASS | PASS | better than v1.0, same as v1.1 |
| T10 Access | PASS (with N) | PASS (with N) | T10/C better: was PARTIAL |
| T11 Change an existing page | PASS | PASS | same; path A keeps the T2 created date now |
| T12 Global / named / scoped / Fluent | PASS / PASS / PASS | PASS | A-named better (0 pre-flight mismatches) |

Totals: 26 runs, 26 pass, no hand fix, no regression. S was not run on most runs. The N check by impersonation passed all 17 checks.

One pre-flight mismatch, not a hand fix: T12/A-scoped assumed app version 1.0.0, but the app is 0.0.1. The tester rebuilt with the answer's own `--scope-version 0.0.1` command. This is the open v1.0 problem for `x_` apps (sections 1.2, CHK-002!, 15.3).

## Prompt problems seen in part 2 (for v1.3)

1. The editor URL of a headless-viewport sub-page needs `/params/is-headless-viewport/true/parent-screen-id/<parent screen>/parent-element-id/viewport_1`. Both T6 answers left it out (EXP-015!, P63).
2. EXP-002! does not say that the theme of one experience (G1) leaves `parent_app` empty. It also points to "18.5", which is not in the prompt; the full ids are in Section 5.1.
3. Path C pre-flight does not check the audience name (ID-029). The A-path "name free" checks do not filter by scope and give no next step.
4. Path C answers write `../built.json` over the generator's own file, and run `verify_readback.py` from `project/`, so the output path needs `../` (14.2).
5. Generators report: the prompt (695 KB) is too big to read whole; rules are cited by bare code; the set A row numbers in 4.1 and 13.1 do not match A.1; UPG-003! against the empty `sys_policy` element; A.2 has no page composition or client script; `sys_domain_path` differs between A.1, A.2 and EXP-021.

## Still not tested

- Equal-width cards in a row (LAY-016): cards take their content width.
- The S check (a Save in UI Builder) on most runs.
- A non-admin write through a cross-scope broker.
- G-P18 and G-P19 from the pattern tests.
