# Prompt v1.9 full rerun of the construct tests T1 to T12 (started 2026-11-30, later)

This rerun checks `prompt/ui_builder_prompt_v1.9.md` on all construct tests. v1.9 adds the critical form-state rule STATE-006!, the build clean-up and tool text fixes, so all tests run again. The rules are the same as `tests/prompt-v1/PLAN.md`: blind generation, no hand fixes, check letters I, Q, R, B, S, N.

## Facts given with every request

- Target: a personal developer instance, UI Builder 30.1.12, Brazil family.
- Names start with "UIBM H<n>", URL paths `uibm-h<n>`. (v1.0 used P, v1.1 used Q, v1.2 used V, v1.3 used W, v1.4 used X, v1.5 used Y, v1.6 used M, v1.7 used N, v1.8 used J. (Z was taken by older tests.) Their pages stay on the instance.)
- Path C: a new Fluent project with scope `x_906694_uibm_h<n>` and name "UIBM H<n> Fluent". The company code is 906694.
- Path A: Global scope unless the request says otherwise.
- Tables: only `incident`. Data the tests change: only incidents whose short description starts with "UIBM H<n>".

## The requests

The v1.0 requests (see `tests/prompt-v1/PLAN.md`), with "P<n>" replaced by "H<n>". As in v1.2:

- **T10.** Each path gets its own role. Path A: `uibm_h10a_viewer`. Path C: a new role in the Fluent app, named as the prompt says for a scoped app.
- **T11.** Second wave. It runs after T2 H is applied and changes the H2 output.

## N checks by impersonation

Testers share one admin browser session, so they never impersonate. One final step runs alone after all other testers. It makes test users with no password (`uibm.h10a.viewer`, `uibm.h10a.agent`, `uibm.h10c.viewer`, `uibm.h10c.agent`, `uibm.h.itil`) and checks T10 and T12 by impersonation.

## Folder layout

`tests/prompt-v1.9/T<n>/A/` and `tests/prompt-v1.9/T<n>/C/` (T12: `A-global`, `A-named`, `A-scoped`, `C`). 29 runs: the 27 runs plus two negative cases. T1/C-taken gets the existing scope `x_906694_uibm_j1`; its pre-flight must find the scope taken; the tester then follows the answer's rename to the `_2` scope (`x_906694_uibm_j1_2`) and installs it at path `uibm-h1t`. T1/C-nametaken gets a free scope `x_906694_uibm_h1n` but the existing name "UIBM J1 Fluent"; its pre-flight must show that only the name is taken. The tester runs only the pre-flight of T1/C-nametaken.

## Alias

Every request gives the now-sdk alias `pdi`, except T1/C, which gives none. Its commands must leave out `-a` and must not invent an alias. Testers always run now-sdk with `-a pdi`, because the default alias on the test Mac points to a work instance.

Every request gives the instance host `dev435256.service-now.com`, except T1/A, which gives none. Testers never use a browser download (Export > XML); they build export files from a now-sdk read.

## Strict T4 check

On one page load: a Save with text makes one incident; then an empty Save makes none; then text, close or cancel, open again and an empty Save makes none; then a reload and an empty Save makes none. The field must be empty each time the modal opens. (v1.8 failed step 2 on both paths.)
