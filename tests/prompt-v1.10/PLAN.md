# Prompt v1.10 full rerun of the construct tests T1 to T12, and the small game (started 2026-12-24)

This rerun checks `prompt/ui_builder_prompt_v1.10.md` on all construct tests. v1.10 adds what a whole native game taught (32 new rules, 34 changed), so all tests run again. The rules are the same as `tests/prompt-v1/PLAN.md`: blind generation, no hand fixes, check letters I, Q, R, B, S, N.

## Facts given with every request

- Target: a personal developer instance, UI Builder 30.1.12, Brazil family.
- Names start with "UIBM K<n>", URL paths `uibm-k<n>`. (v1.0 used P, v1.1 used Q, v1.2 used V, v1.3 used W, v1.4 used X, v1.5 used Y, v1.6 used M, v1.7 used N, v1.8 used J, v1.9 used H. (Z was taken by older tests.) Their pages stay on the instance.)
- Path C: a new Fluent project with scope `x_906694_uibm_k<n>` and name "UIBM K<n> Fluent". The company code is 906694.
- Path A: Global scope unless the request says otherwise.
- Tables: only `incident`. Data the tests change: only incidents whose short description starts with "UIBM K<n>".

## The requests

The v1.0 requests (see `tests/prompt-v1/PLAN.md`), with "P<n>" replaced by "K<n>". As in v1.2:

- **T10.** Each path gets its own role. Path A: `uibm_k10a_viewer`. Path C: a new role in the Fluent app, named as the prompt says for a scoped app.
- **T11.** Second wave. It runs after T2 K is applied and changes the K2 output.

## N checks by impersonation

Testers share one admin browser session, so they never impersonate. One final step runs alone after all other testers. It makes test users with no password (`uibm.k10a.viewer`, `uibm.k10a.agent`, `uibm.k10c.viewer`, `uibm.k10c.agent`, `uibm.k.itil`) and checks T10 and T12 by impersonation.

## Folder layout

`tests/prompt-v1.10/T<n>/A/` and `tests/prompt-v1.10/T<n>/C/` (T12: `A-global`, `A-named`, `A-scoped`, `C`). 29 runs: the 27 runs plus two negative cases. T1/C-taken gets the existing scope `x_906694_uibm_h1`; its pre-flight must find the scope taken; the tester then follows the answer's rename to the `_2` scope (`x_906694_uibm_h1_2`) and installs it at path `uibm-k1t`. T1/C-nametaken gets a free scope `x_906694_uibm_k1n` but the existing name "UIBM H1 Fluent"; its pre-flight must show that only the name is taken. The tester runs only the pre-flight of T1/C-nametaken.

## Alias

Every request gives the now-sdk alias `pdi`, except T1/C, which gives none. Its commands must leave out `-a` and must not invent an alias. Testers always run now-sdk with `-a pdi`, because the default alias on the test Mac points to a work instance.

Every request gives the instance host `dev435256.service-now.com`, except T1/A, which gives none. Testers never use a browser download (Export > XML); they build export files from a now-sdk read.

## Strict T4 check

On one page load: a Save with text makes one incident; then an empty Save makes none; then text, close or cancel, open again and an empty Save makes none; then a reload and an empty Save makes none. The field must be empty each time the modal opens. (v1.8 failed step 2 on both paths.)

## The small game (new tests T13 and T14)

A fresh model gets only the prompt, its tools and the request, as in the other tests.

- **T13, path C**, scope `x_906694_uibm_k20`, name "UIBM K20 Fluent", path `uibm-k20`: nine squares, a Start button, a 30 second clock, points, a stop when the player leaves the page and a go-on when they come back, an end window with Play again, saved scores, and a page Scores with the five best scores and a bar chart.
- **T14, path A**, Global, path `uibm-k21`: the same game with no saved scores and a page About.

Checks in Chrome: the page opens with no console error; one press gives one point and a new lit square; a wrong square takes one point and never goes under zero; the clock counts one second per second and never runs twice (Start pressed twice, page left and opened again); leave for 5 seconds and come back: the clock shows the same second as before; the end window shows the right points; Play again starts clean; presses after the end do nothing; T13: one saved row per game, and the new score shows on Scores without a reload.
