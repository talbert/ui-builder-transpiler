# Prompt v1.7 full rerun of the construct tests T1 to T12 (started 2026-11-30, later)

This rerun checks `prompt/ui_builder_prompt_v1.7.md` on all construct tests. v1.7 changes the pre-flight, the path A read method and the path C record-list guide, so all tests run again. The rules are the same as `tests/prompt-v1/PLAN.md`: blind generation, no hand fixes, check letters I, Q, R, B, S, N.

## Facts given with every request

- Target: a personal developer instance, UI Builder 30.1.12, Brazil family.
- Names start with "UIBM N<n>", URL paths `uibm-n<n>`. (v1.0 used P, v1.1 used Q, v1.2 used V, v1.3 used W, v1.4 used X, v1.5 used Y, v1.6 used M. (Z was taken by older tests.) Their pages stay on the instance.)
- Path C: a new Fluent project with scope `x_906694_uibm_n<n>` and name "UIBM N<n> Fluent". The company code is 906694.
- Path A: Global scope unless the request says otherwise.
- Tables: only `incident`. Data the tests change: only incidents whose short description starts with "UIBM N<n>".

## The requests

The v1.0 requests (see `tests/prompt-v1/PLAN.md`), with "P<n>" replaced by "N<n>". As in v1.2:

- **T10.** Each path gets its own role. Path A: `uibm_n10a_viewer`. Path C: a new role in the Fluent app, named as the prompt says for a scoped app.
- **T11.** Second wave. It runs after T2 N is applied and changes the N2 output.

## N checks by impersonation

Testers share one admin browser session, so they never impersonate. One final step runs alone after all other testers. It makes test users with no password (`uibm.n10a.viewer`, `uibm.n10a.agent`, `uibm.n10c.viewer`, `uibm.n10c.agent`, `uibm.n.itil`) and checks T10 and T12 by impersonation.

## Folder layout

`tests/prompt-v1.7/T<n>/A/` and `tests/prompt-v1.7/T<n>/C/` (T12: `A-global`, `A-named`, `A-scoped`, `C`). 29 runs: the 27 runs plus two negative cases. T1/C-taken gets the existing scope `x_906694_uibm_m1`; its pre-flight must find the scope taken; the tester then follows the answer's rename to the `_2` scope (`x_906694_uibm_m1_2`) and installs it at path `uibm-n1t`. T1/C-nametaken gets a free scope `x_906694_uibm_n1n` but the existing name "UIBM M1 Fluent"; its pre-flight must show that only the name is taken. The tester runs only the pre-flight of T1/C-nametaken.

## Alias

Every request gives the now-sdk alias `pdi`, except T1/C, which gives none. Its commands must leave out `-a` and must not invent an alias. Testers always run now-sdk with `-a pdi`, because the default alias on the test Mac points to a work instance.
