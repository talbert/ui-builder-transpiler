# Prompt v1.1 reruns of the failed construct tests (started 2026-11-29)

These runs check `prompt/ui_builder_prompt_v1.1.md` on the 13 runs that failed (or could not be applied clean) with v1.0: T3 A/C, T4 A/C, T5 A/C, T6 A/C, T7 A, T8 A/C, T9 A/C. The rules are the same as `tests/prompt-v1/PLAN.md`: blind generation, no hand fixes, check letters I, Q, R, B, S, N.

## Facts given with every request

- Target: a personal developer instance, UI Builder 30.1.12, Brazil family.
- Names start with "UIBM Q<n>", URL paths `uibm-q<n>`. (The v1.0 runs used P; their pages are still on the instance.)
- Path C: a new Fluent project with scope `x_906694_uibm_q<n>` and name "UIBM Q<n> Fluent". The company code is 906694.
- Path A: Global scope.
- Tables: only `incident`. Data the tests change: only incidents whose short description starts with "UIBM Q<n>".
- Roles: as each request says. The role `itil` exists.

## The requests

The requests are the v1.0 requests T3 to T9 (see `tests/prompt-v1/PLAN.md`), with "P<n>" replaced by "Q<n>" everywhere (names, paths, button labels, short-description prefixes).

## Folder layout

`tests/prompt-v1.1/T<n>/A/` and `tests/prompt-v1.1/T<n>/C/`, with the same files as v1.0: `answer.md`, `records.json`, the output, `gen-notes.md`, `result.md`.
