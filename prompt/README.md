# UI Builder transpiler prompt

`ui_builder_prompt_v1.4.md` is a system prompt. It makes a language model write a ServiceNow UI Builder experience from a plain description. The output is records you can import or install, not clicks in the editor.

Made and tested for UI Builder 30.1.12 on Brazil for optimal compatibility; it should work reasonably well on near versions.

## Two output paths

- **Path A: update set XML.** The model writes one update set file. You upload it, preview it and commit it.
- **Path C: Fluent SDK.** The model writes a Fluent project (`Record()` rows). You build and install it with the ServiceNow SDK (`now-sdk`).

## Files

| File | What it is |
|---|---|
| `ui_builder_prompt_v1.4.md` | The prompt. A "read index" at the top says which sections to read for which kind of request. |
| `LEDGER.md` | The full rule list (about 500 rules; the ones marked `!` are critical). Each rule names the tests behind it. |
| `tools/` | Python tools the prompt tells the model to run: converters (`to_update_set.py`, `to_fluent.py`, `xml_to_records.py`), checkers (`check_page.py`, `check_update_set.py`), `verify_readback.py` and `splice_record_page.py`. `tools/README.md` explains each one. `selftest.sh` runs their tests. |

## How it was tested

Twelve construct tests (T1 to T12) on a personal developer instance. They cover a plain page, a counter, a list and detail page, a create form in a modal, responsive cards, tabs with a sub-page, a workspace, a form button, a theme for one experience, access by role, a change to an existing page, and the same page in four kinds of scope.

For each run, a fresh model got only the prompt and the tools, with no other help. A tester then applied its output exactly as the answer said and checked it. A run passes only with no hand fix.

| Version | Runs | Passed |
|---|---|---|
| v1.0 | 25 | 12 (and 1 partial) |
| v1.3 | 27 | 27, no hand fix, no regression |
| v1.4 | 28 | 28 (with a negative case for a taken scope), no hand fix, no regression |

The results of every round are in `tests/prompt-v1/`, `tests/prompt-v1.1/`, `tests/prompt-v1.2/`, `tests/prompt-v1.3/` and `tests/prompt-v1.4/`. Start with `RESULTS.md` in each folder.

## Known problems

v1.4 fixed the 10 small problems of v1.3. It still has 7 smaller ones; none made a test fail. They are listed in `tests/prompt-v1.4/RESULTS.md`. Things not yet tested: equal-width cards in a row, a Save in UI Builder after import (the S check), and a non-admin write through a broker in another scope.

## Size

The prompt is about 736 KB. It is too big to read whole in one go, so use the read index at the top.
