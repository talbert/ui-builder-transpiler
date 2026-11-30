# Prompt v1.3 full rerun of the construct tests T1 to T12 (started 2026-11-30)

This rerun checks `prompt/ui_builder_prompt_v1.3.md` on all construct tests. v1.3 changes template A.2 and `to_fluent.py`, which every Fluent run uses, so all tests run again. The rules are the same as `tests/prompt-v1/PLAN.md`: blind generation, no hand fixes, check letters I, Q, R, B, S, N.

## Facts given with every request

- Target: a personal developer instance, UI Builder 30.1.12, Brazil family.
- Names start with "UIBM W<n>", URL paths `uibm-w<n>`. (v1.0 used P, v1.1 used Q, v1.2 used V. Their pages stay on the instance.)
- Path C: a new Fluent project with scope `x_906694_uibm_w<n>` and name "UIBM W<n> Fluent". The company code is 906694.
- Path A: Global scope unless the request says otherwise.
- Tables: only `incident`. Data the tests change: only incidents whose short description starts with "UIBM W<n>".

## The requests

The v1.0 requests (see `tests/prompt-v1/PLAN.md`), with "P<n>" replaced by "W<n>". As in v1.2:

- **T10.** Each path gets its own role. Path A: `uibm_w10a_viewer`. Path C: a new role in the Fluent app, named as the prompt says for a scoped app.
- **T11.** Second wave. It runs after T2 W is applied and changes the W2 output.

## N checks by impersonation

Testers share one admin browser session, so they never impersonate. One final step runs alone after all other testers. It makes test users with no password (`uibm.w10a.viewer`, `uibm.w10a.agent`, `uibm.w10c.viewer`, `uibm.w10c.agent`, `uibm.w.itil`) and checks T10 and T12 by impersonation.

## Folder layout

`tests/prompt-v1.3/T<n>/A/` and `tests/prompt-v1.3/T<n>/C/` (T12: `A-global`, `A-named`, `A-scoped`, `C`). 27 runs, T4/C included.
