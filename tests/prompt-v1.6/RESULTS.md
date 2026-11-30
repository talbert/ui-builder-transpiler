# Prompt v1.6: full rerun of the construct tests T1 to T12 (2026-11-30)

Plan: `PLAN.md`. Blind generation from `prompt/ui_builder_prompt_v1.6.md` only, then apply and check on dev435256 (UI Builder 30.1.12), ending with the N step at about 12:00 to 12:11 Denver. Names `UIBM M<n>`. Every request gave the now-sdk alias `pdi`, except T1/C, which gave none. Details per group: `results-T1-T2-T11.md`, `results-T3.md`, `results-T4.md`, `results-T5.md`, `results-T6.md`, `results-T7-T8.md`, `results-T9.md`, `results-T10.md`, `results-T12.md`, `results-N.md`.

| Test | Path A | Path C | Against v1.0 to v1.5 |
|---|---|---|---|
| T1 Hello page | PASS | PASS | same; T1/C (no alias given) has no `-a`, says the default alias is used, invents none |
| T1/C-taken (negative: scope taken) | | PASS | the answer says choose another scope and does not install |
| T1/C-nametaken (negative: only the name taken) | | PASS | proposes a free new name and says check again |
| T2 Counter | PASS | PASS | same |
| T3 Incident list and detail | PASS | PASS | same |
| T4 Create form in a modal | PASS (with N) | PASS (with N) | same |
| T5 Responsive cards | PASS | PASS | same |
| T6 Tabs and a sub-page | PASS | PASS | same |
| T7 Workspace | PASS | PASS | same |
| T8 Form button | PASS (with N) | PASS (with N) | same |
| T9 Theme for one experience | PASS | PASS | same |
| T10 Access | PASS (with N) | PASS (with N) | same |
| T11 Change an existing page | PASS | PASS | same |
| T12 Global / named / scoped / Fluent | PASS / PASS / PASS | PASS | same; A-named needs one rebuild step the answer gives (version left empty) |

Totals: 29 runs, 29 pass, no hand fix, no regression. S was not run. The N check by impersonation passed all 15 checks.

The three v1.5 problems are fixed in the tests: no answer invented an alias or kept a placeholder; every Heading has `level`; the name-only case gives a concrete new name and "check again".

New tested facts (added to the monograph, chapters 16 and 18): only one update set commit runs at a time ("Another update operation is being performed"; a retry works); the Fluent editor banner changed from "Private application scope" to "Different application scope" for the same page within about 10 minutes.

## Small problems still seen (none made a run fail)

1. FLU-043 naming rule: on an app part that ends in a digit, "+2" can give a scope that is already taken (`x_906694_uibm_m12` belongs to T12); it does not say "then 3, 4, ..." or mention the 18-character scope limit. For a name without the user's prefix it gives a clumsy name ("UIBM M1 UIBM Y1 Fluent").
2. Section 14.2 step 0 compares a found scope with the project's `scopeId`, but `new-scope-id` runs after step 0.
3. Path A pre-flight and read-back assume `npx now-sdk` from a Fluent project folder, which a path A user does not have.
4. The path C record list must be pieced together from A.1 and its notes (`sys_domain_path`, role row).
5. Tool texts out of date: `tools/README.md` says "version 1.4"; the `verify_readback.py` docstring and line 38 still describe V01 to V10 and the v1.5 alias behaviour; the Fluent template `package.json` has `now-sdk install` with no `-a`.
