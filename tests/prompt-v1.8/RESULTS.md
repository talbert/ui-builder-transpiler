# Prompt v1.8: full rerun of the construct tests T1 to T12 (2026-11-30)

Plan: `PLAN.md`. Blind generation from `prompt/ui_builder_prompt_v1.8.md` only, then apply and check on dev435256 (UI Builder 30.1.12), ending with the N step at 14:49 to 14:52 Denver. Names `UIBM J<n>`. Every request gave the alias `pdi` (except T1/C) and the instance host (except T1/A). No tester used a browser download. Details per group: `results-T1-T2-T11.md`, `results-T3.md`, `results-T4.md`, `results-T5.md`, `results-T6.md`, `results-T7-T8.md`, `results-T9.md`, `results-T10.md`, `results-T12.md`, `results-N.md`.

| Test | Path A | Path C | Against v1.0 to v1.7 |
|---|---|---|---|
| T1 Hello page | PASS | PASS | same; T1/A (no host given) keeps one `<instance>` placeholder, says once to replace it, and `verify_readback` refuses it (V12) |
| T1/C-taken (scope taken, renamed, installed) | | PASS | renamed to `x_906694_uibm_n1_2` / "UIBM N1 Fluent 2", installed at `uibm-j1t` |
| T1/C-nametaken (only the name taken) | | PASS | gives "UIBM N1 Fluent 2", then 3 |
| T2 Counter | PASS | PASS | same |
| T3 Incident list and detail | PASS | PASS | same |
| **T4 Create form in a modal** | **FAIL (N)** | **FAIL (N)** | **regression**: see below |
| T5 Responsive cards | PASS | PASS | same |
| T6 Tabs and a sub-page | PASS | PASS | same |
| T7 Workspace | PASS | PASS | same |
| T8 Form button | PASS (with N) | PASS (with N) | same |
| T9 Theme for one experience | PASS | PASS | same |
| T10 Access | PASS (with N) | PASS (with N) | same |
| T11 Change an existing page | PASS | PASS | same |
| T12 Global / named / scoped / Fluent | PASS / PASS / PASS | PASS | same |

Totals: 29 runs, 27 pass, 2 fail (T4 on both paths, letter N). No hand fix in a passing run. The N check by impersonation passed all 16 checks.

## The T4 failure

The first Save works: "UIBM J4 test A" made INC0010193 and showed its number. But an empty Save made after it sent the old text and made a second incident (INC0010194; on path C INC0010198). On a freshly loaded page an empty Save is refused, as it should be.

Cause: the Input writes its text into the client state `shortDescription`, and nothing clears that state after a create. When the modal opens again, the Input shows empty, but the state still holds the last text, and an empty field sends no `NOW_INPUT#VALUE_SET`. The v1.7 T4/A answer happened to bind the Input `value` to the state and clear it; the v1.8 answers did not. Earlier testers probably ran the empty Save only on a fresh page, so the earlier PASS results may have hidden the same gap. Fix for the prompt (P43, P56, Section 7.6): after a create, clear the state, and bind the Input `value` to it. The tester tried this on T4/A to learn, then put it back.

New tested fact (added to the monograph, chapter 7): a Custom modal Input is empty when the modal opens again, but the client state keeps the last text.

## Small problems still seen

1. The FLU-043 clean-up after the generator's own build names only `dist/` and `target/`; the build also writes `.now/` and `src/fluent/generated/keys.ts`, and npm writes `node_modules/` and `package-lock.json`. The row count it quotes comes from a build the user does not get.
2. A given alias does not say whether A9 (global now-sdk) is yes; Section 14.1's default is unclear.
3. Tool texts: `tools/README.md` lines 39 and 218 still describe the removed `npm run deploy`; `verify_readback.py` still prints `--urls <instance URL>`; Section 0.3 says "Still open after version 1.6".
4. The FLU-043 shortened scope (`x_906694_uibm_j1_2`) can look like a copy of another app's scope.
5. ACC-004! (write four ACL fields) against `to_fluent.py`, which leaves them out of `Acl()`.
