# Prompt v1.4: full rerun of the construct tests T1 to T12 (2026-11-30)

Plan: `PLAN.md`. Blind generation from `prompt/ui_builder_prompt_v1.4.md` only, then apply and check on dev435256 (UI Builder 30.1.12), ending with the N step at 02:03 to 02:08 Denver. Names `UIBM X<n>`. Details per group: `results-T1-T2-T11.md`, `results-T3.md`, `results-T4.md`, `results-T5.md`, `results-T6.md`, `results-T7-T8.md`, `results-T9.md`, `results-T10.md`, `results-T12.md`, `results-N.md`.

| Test | Path A | Path C | Against v1.0 to v1.3 |
|---|---|---|---|
| T1 Hello page | PASS | PASS | same |
| T1/C-taken (negative case) | | PASS | new: the pre-flight found `x_906694_uibm_w1` taken and stopped |
| T2 Counter | PASS | PASS | same |
| T3 Incident list and detail | PASS | PASS | same; text now renders as `<p>`, not h1 |
| T4 Create form in a modal | PASS (with N) | PASS (with N) | same |
| T5 Responsive cards | PASS | PASS | same |
| T6 Tabs and a sub-page | PASS | PASS | same (T6/A needed one reload on the first open; see below) |
| T7 Workspace | PASS | PASS | same; the splice writes to a new file |
| T8 Form button | PASS (with N) | PASS (with N) | same |
| T9 Theme for one experience | PASS | PASS | same |
| T10 Access | PASS (with N) | PASS (with N) | same; answers check the route ACL rows |
| T11 Change an existing page | PASS | PASS | same |
| T12 Global / named / scoped / Fluent | PASS / PASS / PASS | PASS | same |

Totals: 28 runs, 28 pass, no hand fix, no regression. S was not run. The N check by impersonation passed all 17 checks.

What the v1.4 fixes did in the tests: every page has `bundles` and screen `event_mappings` as `[]`; `propertyValues` hold only the set properties; every new path C app has the free-scope pre-flight (FLU-043); T3 text renders as a paragraph; T7/A and T8/A splice with `-o`; T10 answers check the route ACL rows; on path C the audience `api_name` is stored as written.

One unexplained note: on the first open of T6/A, about 1 minute after the commit, the Details tab showed no number and made no data call. A reload fixed it, and it did not happen again.

New tested facts (added to the monograph, chapters 7 and 13): a Button with no `variant` is `secondary`; a `sys_user_role` row and `sys_ux_applicability_m2m_screen` rows count under `sys_metadata` in a Fluent app.

## Small problems seen (none made a run fail)

1. Rule SCR-012 still contradicts trap 18 and ID-027 on the audience `api_name`. LEDGER rule EXP-034 still says the templates write the test-values row.
2. `required_translations` has two entry shapes (A.1 and A.2) with no default; EDT-004 and ID-021 differ on `code` (`""` against null).
3. Appendix H gives no component defaults, so "write only properties that differ from the default" (PJ-022) is hard to follow. The Button default is now known: `secondary`.
4. FLU-043 should tell the user to read the scope field, to see whether the scope or only the name is taken.
5. `verify_readback.py`: the V02 note prints an empty value, and an empty read-back file is reported as MISSING.
6. Text slips in single answers: a row count after the splice (31 against 30), a literal `<alias>` in saved commands, a wrong manifest file name.
7. Generators again found the prompt too big to read whole (736 KB); they used the read index.
