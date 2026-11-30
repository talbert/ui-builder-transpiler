# Prompt v1.3: full rerun of the construct tests T1 to T12 (2026-11-30)

Plan: `PLAN.md`. Blind generation from `prompt/ui_builder_prompt_v1.3.md` only, then apply and check on dev435256 (UI Builder 30.1.12), about 00:15 to 00:58 Denver. Names `UIBM W<n>`. Details per group: `results-T1-T2-T11.md`, `results-T3.md`, `results-T4.md`, `results-T5.md`, `results-T6.md`, `results-T7-T8.md`, `results-T9.md`, `results-T10.md`, `results-T12.md`, `results-N.md`.

| Test | Path A | Path C | Against v1.0 / v1.1 / v1.2 |
|---|---|---|---|
| T1 Hello page | PASS | PASS | same |
| T2 Counter | PASS | PASS | same |
| T3 Incident list and detail | PASS | PASS | same as v1.1 and v1.2 |
| T4 Create form in a modal | PASS (with N) | PASS (with N) | same as v1.2 |
| T5 Responsive cards | PASS | PASS | same as v1.1 and v1.2 |
| T6 Tabs and a sub-page | PASS | PASS | same; the sub-page editor URL is now right |
| T7 Workspace | PASS | PASS | same |
| T8 Form button | PASS (with N) | PASS (with N) | same |
| T9 Theme for one experience | PASS | PASS | same |
| T10 Access | PASS (with N) | PASS (with N) | same; path C audience name is now checked |
| T11 Change an existing page | PASS | PASS | same |
| T12 Global / named / scoped / Fluent | PASS / PASS / PASS | PASS | A-scoped better: the app version now matches with no rebuild |

Totals: 27 runs, 27 pass, no hand fix, no regression. S was not run. The N check by impersonation passed all 14 required checks and 3 extra checks.

## Known prompt problems (small; none made a run fail)

1. "P" numbers mean two things: patterns P01 to P97 and checker findings P01 to P43.
2. Two defaults for `bundles` and screen `event_mappings`: `""` in Sections 2.2, 3.5 and A.1, `[]` in the A.1 notes (EDT-004).
3. `propertyValues`: Section 2.3 (only set properties), PJ-022 (every property with its default) and A.1 disagree.
4. Template A.2 uses the old 13-key node form (no `preset`, `"styles": {}`).
5. Section 0 still says A.1 and A.2 hold the test-values row; v1.3 took it out.
6. No pre-flight check that a new `x_` scope is free.
7. Example 13.4.1 checks the UI Builder "Roles" field, against ACC-014! and Section 10.2.
8. Section 4.5: a splice in place cannot run twice; always use `-o`.
9. P02: the Stylized text tag default is h1; tell the model to set it.
10. Section 6.5 trap 18 says the audience `api_name` is not stored as written on path C; the test shows it is.
