# Prompt v1.9: full rerun of the construct tests T1 to T12 (2026-11-30)

Plan: `PLAN.md`. Blind generation from `prompt/ui_builder_prompt_v1.9.md` only, then apply and check on dev435256 (UI Builder 30.1.12), ending with the N step at 16:03 to 16:06 Denver. Names `UIBM H<n>`. Details per group: `results-T1-T2-T11.md`, `results-T3.md`, `results-T4.md`, `results-T5.md`, `results-T6.md`, `results-T7-T8.md`, `results-T9.md`, `results-T10.md`, `results-T12.md`, `results-N.md`.

| Test | Path A | Path C | Against v1.0 to v1.8 |
|---|---|---|---|
| T1 Hello page | PASS | PASS | same |
| T1/C-taken (scope taken, renamed, installed) | | PASS | `x_906694_uibm_j1_2` / "UIBM J1 Fluent 2" installed at `uibm-h1t` |
| T1/C-nametaken (only the name taken) | | PASS | "UIBM J1 Fluent 2", then 3 |
| T2 Counter | PASS | PASS | same |
| T3 Incident list and detail | PASS | PASS | same |
| **T4 Create form in a modal** | **PASS (strict N)** | **PASS (strict N)** | better than v1.8 (FAIL N); all 4 strict steps pass |
| T5 Responsive cards | PASS | PASS | same |
| T6 Tabs and a sub-page | PASS | PASS | same |
| T7 Workspace | PASS | PASS | same |
| T8 Form button | PASS (with N) | PASS (with N) | same |
| T9 Theme for one experience | PASS | PASS | same |
| T10 Access | PASS (with N) | PASS (with N) | same |
| T11 Change an existing page | PASS | PASS | same |
| T12 Global / named / scoped / Fluent | PASS / PASS / PASS | PASS | same |

Totals: 29 runs, 29 pass, no hand fix, no regression. S was not run. The N check by impersonation passed all 15 checks.

Strict T4 check (one page load): a Save with text made one incident; an empty Save after it made none; text, close, open again and an empty Save made none; a reload and an empty Save made none. The field was empty each time the modal opened.

## Problems seen, sorted by size

### Could mislead a user (worth fixing)

1. **A loop in the scope-taken branch.** Step 0 (FLU-043, 14.2, 15.3) adds a query for "the scope without its `_<n>`". When the `_2` name needs no shortening, that query always finds the original taken scope, so a literal reader would "cut again" forever. The extra query is only meant for a shortened scope.
2. **`now-sdk` with no `-a` in the Fluent template.** The template README and the `transform` script in `package.json` still run `now-sdk` without `-a`, so they use the default alias. On a machine where the default alias points to another instance, that command goes there.
3. **Where `records.json` lives.** Section 6.1 says inside the project; the output rules say next to the answer. Commands that use `../` paths can then point at the wrong copy.
4. **A second rename.** "Change each hit of the scope string" is unsafe when renaming again (`_2` then `_3`).
5. **Saved command files hold the generator's own absolute paths.** The prompt does not tell the user to run `verify_readback.py` again in their own folder.

### Cosmetic (a model or user works around it)

- The answer with no alias says "default alias is used" three times, not once.
- The rule "never save a file that holds `<instance>`" also catches `answer.md`, which must hold it.
- Two places word the new-name rule differently (0.3 against 14.2).
- No rule for ties in "newest", no default button label, no names for the editor's warnings, no rule for non-ASCII labels.
- The path pre-flight needs a second read to tell `/now/` from `/x/<code>/` (adding the field `sys_scope.scope` would fix it).
- The P51 example reuses a heading id; one tool count is quoted as "about 50" where the tools print 85.
- Generators again noted the prompt (822 KB) is too big to read whole; they used the read index.

## New tested facts (added to the monograph)

Clearing the state when the modal opens works (STATE-006! part c); on path C an emit of `MODAL_SELECTED_RELAY_<page>` with `showModal` false closes the Custom modal; a notification with the same text is not shown twice; a 32-hex `Now.ID` used as the `Workspace()` `$id` becomes the registry sys_id in one build; an upload of an already loaded update set makes no second retrieved set.
