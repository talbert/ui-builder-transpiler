# Prompt v1.5: full rerun of the construct tests T1 to T12 (2026-11-30)

Plan: `PLAN.md`. Blind generation from `prompt/ui_builder_prompt_v1.5.md` only, then apply and check on dev435256 (UI Builder 30.1.12), ending with the N step at about 10:25 to 10:33 Denver. Names `UIBM Y<n>`. Details per group: `results-T1-T2-T11.md`, `results-T3.md`, `results-T4.md`, `results-T5.md`, `results-T6.md`, `results-T7-T8.md`, `results-T9.md`, `results-T10.md`, `results-T12.md`, `results-N.md`.

| Test | Path A | Path C | Against v1.0 to v1.4 |
|---|---|---|---|
| T1 Hello page | PASS | PASS | same |
| T1/C-taken (negative: scope taken) | | PASS | the pre-flight found `x_906694_uibm_x1` taken; the answer says do not install |
| T1/C-nametaken (negative: only the name taken) | | PASS | new: the pre-flight found only "UIBM X1 Fluent" taken; the answer says keep the scope, rename the app, check again |
| T2 Counter | PASS | PASS | same |
| T3 Incident list and detail | PASS | PASS | same |
| T4 Create form in a modal | PASS (with N) | PASS (with N) | same |
| T5 Responsive cards | PASS | PASS | same |
| T6 Tabs and a sub-page | PASS | PASS | same |
| T7 Workspace | PASS | PASS | same; the answer quotes the splice row count the tool printed (30) |
| T8 Form button | PASS (with N) | PASS (with N) | same |
| T9 Theme for one experience | PASS | PASS | same |
| T10 Access | PASS (with N) | PASS (with N) | same; manifest name right |
| T11 Change an existing page | PASS | PASS | same |
| T12 Global / named / scoped / Fluent | PASS / PASS / PASS | PASS | same; the A-scoped manifest name is now right |

Totals: 29 runs, 29 pass, no hand fix, no regression. S was not run. The N check by impersonation passed all 17 checks.

New tested facts (added to the monograph, chapters 7 and 10): a Button tooltip can cover the button above it and catch a click; an Input bound to a cleared client state is empty on the next modal open; the Fluent form of a `client_script` form button works with no payload rows.

## New problems that v1.5 brought in (none made a run fail)

1. **No question for the `now-sdk` alias.** CHK-017 and Section 14 now say every saved command must carry the user's alias, and `verify_readback.py` warns without one. But the ask-first list (15.1) has no alias question and no default. So answers made up aliases (`pdi`, `uibm-pdi`, `uibm-y4-pdi`, `pdi-y12`), one kept `YOUR_ALIAS`, and one kept a literal `<alias>`.
2. **Heading `level`.** Appendix H.3 calls `level` "1" a default, so PJ-022 says to leave it out. But Section 2.3, P01, 13.4.1 and the A.1 and A.2 templates write it.
3. **FLU-043 "only the name taken"** proposes no new name, and Section 14.2's apply steps do not include the FLU-043 pre-flight (only the fluent_template README does).

## Older small problems still seen

- ACC-004! says to always write four fields on ACL rows; A.2 and `to_fluent.py` leave them out of `Acl()` and rely on defaults (ACC-033).
- The path C record list must be pieced together from A.1 notes, 3.8 and 8.3.
- The Fluent editor banner still varies ("Private application scope" for Y7, "Different application scope" for Y8).
- Section 14.4 expects the ACL `type` "ux_route", but the query shows a sys_id.
