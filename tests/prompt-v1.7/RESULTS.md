# Prompt v1.7: full rerun of the construct tests T1 to T12 (2026-11-30)

Plan: `PLAN.md`. Blind generation from `prompt/ui_builder_prompt_v1.7.md` only, then apply and check on dev435256 (UI Builder 30.1.12), ending with the N step at about 13:45 to 13:51 Denver. Names `UIBM N<n>`. Every request gave the now-sdk alias `pdi`, except T1/C. Details per group: `results-T1-T2-T11.md`, `results-T3.md`, `results-T4.md`, `results-T5.md`, `results-T6.md`, `results-T7-T8.md`, `results-T9.md`, `results-T10.md`, `results-T12.md`, `results-N.md`.

| Test | Path A | Path C | Against v1.0 to v1.6 |
|---|---|---|---|
| T1 Hello page | PASS | PASS | same; path A read-back by list URLs and by a global now-sdk both work |
| T1/C-taken (scope taken, then renamed and installed) | | PASS | better: the answer renamed to `x_906694_uibm_m1_2` / "UIBM M1 Fluent 2", installed at `uibm-n1t`, and the page ran |
| T1/C-nametaken (only the name taken) | | PASS | proposes the free name "UIBM N1 Hello" and says check again |
| T2 Counter | PASS | PASS | same |
| T3 Incident list and detail | PASS | PASS | same |
| T4 Create form in a modal | PASS (with N) | PASS (with N) | same |
| T5 Responsive cards | PASS | PASS | same |
| T6 Tabs and a sub-page | PASS | PASS | same |
| T7 Workspace | PASS | PASS | same |
| T8 Form button | PASS (with N) | PASS (with N) | same |
| T9 Theme for one experience | PASS | PASS | same |
| T10 Access | PASS (with N) | PASS (with N) | same |
| T11 Change an existing page | PASS | PASS | same |
| T12 Global / named / scoped / Fluent | PASS / PASS / PASS | PASS | A-named better: no rebuild step |

Totals: 29 runs, 29 pass, no hand fix, no regression. S was not run. The N check by impersonation passed all 20 checks.

New tested fact (added to the monograph, chapter 14): a Fluent project built for a taken scope, then renamed to the `_2` scope with the same `scopeId`, installs clean under an 18-character scope and leaves the old app alone.

## Small problems still seen (none made a run fail)

1. **No question for the instance host.** The v1.7 path A read-back default is list URLs, but the prompt never asks for the instance name, so the URLs keep `https://<instance>`, and `verify_readback.py --urls` accepts the placeholder. Saving 12 browser pages by hand is also slow; testers used the global now-sdk way.
2. **Step 0 against a generator's own build.** Step 0 must run before `new-scope-id`, but a generator that builds locally needs a `scopeId` first. The prompt does not say whether to set a temporary id.
3. **Naming rules.** "Shorten the app part" gives no rule for how (one generator got 19 characters with `_2`). The scope-taken branch ("name + 2") and the name-taken branch ("prefix + purpose") give different names for the same app; "prefix + purpose" can equal the experience name.
4. **Pre-flight gaps.** No check that the route ACL name `now.<path>.*` is free; the path check does not cover a parent path (ID-006!).
5. Smaller: `verify_readback.py` notes `__status` in JSONv2 files as V06; the Fluent template `deploy` script has no `-a`; P51 still calls the repeater form untested.
