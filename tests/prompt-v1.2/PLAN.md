# Prompt v1.2 full rerun of the construct tests T1 to T12 (started 2026-11-29)

This rerun checks `prompt/ui_builder_prompt_v1.2.md` on all construct tests. The goal is to see whether the v1.2 changes broke anything that passed before. The rules are the same as `tests/prompt-v1/PLAN.md`: blind generation, no hand fixes, check letters I, Q, R, B, S, N.

## Facts given with every request

- Target: a personal developer instance, UI Builder 30.1.12, Brazil family.
- Names start with "UIBM V<n>", URL paths `uibm-v<n>`. (v1.0 used P, v1.1 used Q. Their pages stay on the instance.)
- Path C: a new Fluent project with scope `x_906694_uibm_v<n>` and name "UIBM V<n> Fluent". The company code is 906694.
- Path A: Global scope unless the request says otherwise.
- Tables: only `incident`. Data the tests change: only incidents whose short description starts with "UIBM V<n>".

## The requests

The v1.0 requests (see `tests/prompt-v1/PLAN.md`), with "P<n>" replaced by "V<n>". Two changes:

- **T10.** Each path gets its own role. Path A: `uibm_v10a_viewer`. Path C: a new role in the Fluent app, named as the prompt says for a scoped app. (v1.0 gave both paths the same name, so T10/C was only PARTIAL.)
- **T11.** Second wave. It runs after T2 V is applied and changes the V2 output.

## N checks by impersonation

Testers share one admin browser session, so they never impersonate. One final step runs alone after all other testers: it makes test users with no password (`uibm.v10a.viewer`, `uibm.v10a.agent`, `uibm.v10c.viewer`, `uibm.v10c.agent`, `uibm.v.itil`) and checks T10 and T12 by impersonation.

## Folder layout

`tests/prompt-v1.2/T<n>/A/` and `tests/prompt-v1.2/T<n>/C/` (T12: `A-global`, `A-named`, `A-scoped`, `C`). T4/C is already done (folder `T4/C2`, scope `x_906694_uibm_t4`) and is not run again.
