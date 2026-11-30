# Prompt v1.4 full rerun of the construct tests T1 to T12 (started 2026-11-30, later)

This rerun checks `prompt/ui_builder_prompt_v1.4.md` on all construct tests. v1.4 changes templates A.1 and A.2 and the checker `check_page.py`, which every run uses, so all tests run again. The rules are the same as `tests/prompt-v1/PLAN.md`: blind generation, no hand fixes, check letters I, Q, R, B, S, N.

## Facts given with every request

- Target: a personal developer instance, UI Builder 30.1.12, Brazil family.
- Names start with "UIBM X<n>", URL paths `uibm-x<n>`. (v1.0 used P, v1.1 used Q, v1.2 used V, v1.3 used W. Their pages stay on the instance.)
- Path C: a new Fluent project with scope `x_906694_uibm_x<n>` and name "UIBM X<n> Fluent". The company code is 906694.
- Path A: Global scope unless the request says otherwise.
- Tables: only `incident`. Data the tests change: only incidents whose short description starts with "UIBM X<n>".

## The requests

The v1.0 requests (see `tests/prompt-v1/PLAN.md`), with "P<n>" replaced by "X<n>". As in v1.2:

- **T10.** Each path gets its own role. Path A: `uibm_x10a_viewer`. Path C: a new role in the Fluent app, named as the prompt says for a scoped app.
- **T11.** Second wave. It runs after T2 X is applied and changes the X2 output.

## N checks by impersonation

Testers share one admin browser session, so they never impersonate. One final step runs alone after all other testers. It makes test users with no password (`uibm.x10a.viewer`, `uibm.x10a.agent`, `uibm.x10c.viewer`, `uibm.x10c.agent`, `uibm.x.itil`) and checks T10 and T12 by impersonation.

## Folder layout

`tests/prompt-v1.4/T<n>/A/` and `tests/prompt-v1.4/T<n>/C/` (T12: `A-global`, `A-named`, `A-scoped`, `C`). 28 runs: the 27 runs plus T1/C-taken, a negative case. Its answer gets the existing scope `x_906694_uibm_w1`; the tester runs only its pre-flight, which must find the scope taken and stop.
