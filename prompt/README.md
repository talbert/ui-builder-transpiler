# UI Builder transpiler prompt

`ui_builder_prompt_v1.10.md` is a system prompt. It makes a language model write a ServiceNow UI Builder experience from a plain description. The output is records you can import or install, not clicks in the editor.

Made and tested for UI Builder 30.1.12 on Brazil for optimal compatibility; it should work reasonably well on near versions.

## Before you start

- The prompt asks which `now-sdk` alias to use (`now-sdk auth --list` shows them). If you give none, its commands leave out `-a` and use your default alias, so check that your default alias points to the instance you mean.
- It also asks for your instance host name (for example `dev12345.service-now.com`). If you give none, its read-back URLs say `https://<instance>`; put your instance name there.

## Two output paths

- **Path A: update set XML.** The model writes one update set file. You upload it, preview it and commit it.
- **Path C: Fluent SDK.** The model writes a Fluent project (`Record()` rows). You build and install it with the ServiceNow SDK (`now-sdk`).

## Files

| File | What it is |
|---|---|
| `ui_builder_prompt_v1.10.md` | The prompt. A "read index" at the top says which sections to read for which kind of request. |
| `LEDGER.md` | The full rule list (546 rules; the ones marked `!` are critical). Each rule names the tests behind it. |
| `tools/` | Python tools the prompt tells the model to run: converters (`to_update_set.py`, `to_fluent.py`, `xml_to_records.py`), checkers (`check_page.py`, `check_update_set.py`), `verify_readback.py` and `splice_record_page.py`. `tools/README.md` explains each one. `selftest.sh` runs their tests. |

## How it was tested

Twelve construct tests (T1 to T12) on a personal developer instance. They cover a plain page, a counter, a list and detail page, a create form in a modal, responsive cards, tabs with a sub-page, a workspace, a form button, a theme for one experience, access by role, a change to an existing page, and the same page in four kinds of scope. From v1.4 on, negative cases check that the answer stops or renames when the app scope or name is already taken.

For each run, a fresh model got only the prompt and the tools, with no other help. A tester then applied its output exactly as the answer said and checked it. A run passes only with no hand fix.

| Version | Runs | Passed |
|---|---|---|
| v1.0 | 25 | 12 (and 1 partial) |
| v1.3 | 27 | 27 |
| v1.4 | 28 | 28 |
| v1.5 | 29 | 29 |
| v1.6 | 29 | 29 |
| v1.7 | 29 | 29 |
| v1.8 | 29 | 27: the create form failed a stricter check (an empty Save after a good Save reused the old text) |
| v1.9 | 29 | 29, including that stricter check, no hand fix, no regression |
| v1.10, first round | 29 | 26: stricter checks found two faults. The create form saved a text that the user had typed and then deleted (v1.9 has this fault too), and the small game could show the points of an earlier game |
| v1.10, second round | 30 | 30, after both faults were fixed, with the stricter checks, no hand fix |

New in v1.10: tests T13 and T14. A fresh model gets a request for a small game (nine squares, a clock, points, an end window, saved scores, a chart) and writes it from the prompt alone, once as a Fluent app and once as an update set. Both run.

The results of every round are in `tests/prompt-v1/` to `tests/prompt-v1.10/`. Start with `RESULTS.md` in each folder.

After the last round, 37 small word fixes went in: contradictions, missing quotes in commands, and details that the round had proved. The tool tests ran again after them; the page tests did not.

## Known issues

None of these made a test fail. They are on the list for the next version.

1. **A record that is missing or not allowed.** A page that shows one record says nothing when the record does not exist or the user may not read it. The user sees empty values.
2. **Lists that others change.** A list of the newest records is not read again when somebody outside the app adds a record. The user must reload the page.
3. **Saving from an app of its own.** An insert from a scoped app was tested only with the permissive setting for cross-scope access. The strict setting is not tested.
4. **Cards of equal width.** A row of cards takes the width of each title. There is no tested form for equal widths that also becomes one column on a phone.
5. **A workspace on path A.** The prompt must take the record page from your instance or from a small Fluent project that is never installed. It names both ways but gives few steps for the second.
6. **An app that exists already.** Its version (0.0.1) is a guess until you run the check that the answer gives you.
7. **Colours of the header.** A theme for one app can set the colour of the header bar. No setting for the colour of its text is known.

Longer lists are in `tests/prompt-v1.10/RESULTS.md`. Not tested yet: Safari, Firefox, a real phone, a screen reader, and a Save in UI Builder after an import.

## Size

The prompt is about 960 KB. It is too big to read whole in one go, so use the read index at the top.
