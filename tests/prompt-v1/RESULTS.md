# Prompt v1.0: results of the construct tests T1 to T12 (2026-11-29)

Blind generation from the prompt only, then apply and check on dev435256 (UI Builder 30.1.12). A run passes only with no hand fix. Details per run: `T<n>/<path>/result.md`; batch files `results-T1-T3.md`, `results-T4-T6.md`, `results-T7-T9.md`, `results-T10-T12.md`, `results-T11.md`. Prompt problems: `PROMPT-ISSUES.md`.

| Test | Path A (update set XML) | Path C (Fluent) | Cause of a failure |
|---|---|---|---|
| T1 Hello page | PASS | PASS | |
| T2 Counter | PASS | PASS | |
| T3 Incident list and detail | FAIL (R, B) | FAIL (R, B) | `repeatWith` written in `propertyValues` (R7) |
| T4 Create form in a modal | FAIL (R) | FAIL (R) | no `version` in `overrides.layout` (R1) |
| T5 Responsive cards | FAIL (R) | FAIL (R) | R1; cards squashed when stacked (R2) |
| T6 Tabs and a sub-page | FAIL (R) | FAIL (R) | R1 |
| T7 Workspace | FAIL (I) | PASS | record-page export cannot be spliced in (R21) |
| T8 Form button | FAIL (I) | FAIL (I) | R21; Fluent build needs `client_action: ''` and literal values (R23, R24) |
| T9 Theme for one experience | FAIL (R) | FAIL (R) | wrong CSS variable for the portal header (R25) |
| T10 Access | PASS (admin checks) | PARTIAL | test plan gave both paths the same role name (R13, R14) |
| T11 Change an existing page | PASS | PASS | |
| T12 Global / named / scoped / Fluent | PASS / PASS / PASS | PASS | |

Totals: 25 runs. 12 pass, 1 partial, 12 fail. Every failed run worked after the recorded hand fixes, so each failure points to a specific prompt or tool fix. N and the variant checks for T10 and T12 were run later by impersonation and all passed (see `results-T10-T12.md`).

The platform shell theme (Coral) was checked before and after T9 and never changed.
