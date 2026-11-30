# Prompt v1.6 full rerun of the construct tests T1 to T12 (started 2026-11-30, later)

This rerun checks `prompt/ui_builder_prompt_v1.6.md` on all construct tests. v1.6 changes the alias text and tool messages every run uses, so all tests run again. The rules are the same as `tests/prompt-v1/PLAN.md`: blind generation, no hand fixes, check letters I, Q, R, B, S, N.

## Facts given with every request

- Target: a personal developer instance, UI Builder 30.1.12, Brazil family.
- Names start with "UIBM M<n>", URL paths `uibm-m<n>`. (v1.0 used P, v1.1 used Q, v1.2 used V, v1.3 used W, v1.4 used X, v1.5 used Y. (Z was taken by older tests.) Their pages stay on the instance.)
- Path C: a new Fluent project with scope `x_906694_uibm_m<n>` and name "UIBM M<n> Fluent". The company code is 906694.
- Path A: Global scope unless the request says otherwise.
- Tables: only `incident`. Data the tests change: only incidents whose short description starts with "UIBM M<n>".

## The requests

The v1.0 requests (see `tests/prompt-v1/PLAN.md`), with "P<n>" replaced by "M<n>". As in v1.2:

- **T10.** Each path gets its own role. Path A: `uibm_m10a_viewer`. Path C: a new role in the Fluent app, named as the prompt says for a scoped app.
- **T11.** Second wave. It runs after T2 M is applied and changes the M2 output.

## N checks by impersonation

Testers share one admin browser session, so they never impersonate. One final step runs alone after all other testers. It makes test users with no password (`uibm.m10a.viewer`, `uibm.m10a.agent`, `uibm.m10c.viewer`, `uibm.m10c.agent`, `uibm.m.itil`) and checks T10 and T12 by impersonation.

## Folder layout

`tests/prompt-v1.6/T<n>/A/` and `tests/prompt-v1.6/T<n>/C/` (T12: `A-global`, `A-named`, `A-scoped`, `C`). 29 runs: the 27 runs plus two negative cases. T1/C-taken gets the existing scope `x_906694_uibm_y1`; its pre-flight must find the scope taken and stop. T1/C-nametaken gets a free scope `x_906694_uibm_m1n` but the existing name "UIBM Y1 Fluent"; its pre-flight must show that only the name is taken. Testers run only the pre-flight of these two.

## Alias

Every request gives the now-sdk alias `pdi`, except T1/C, which gives none. Its commands must leave out `-a` and must not invent an alias. Testers always run now-sdk with `-a pdi`, because the default alias on the test Mac points to a work instance.
