# UI Builder transpiler prompt

`ui_builder_prompt_v1.9.md` is a system prompt. It makes a language model write a ServiceNow UI Builder experience from a plain description. The output is records you can import or install, not clicks in the editor.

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
| `ui_builder_prompt_v1.9.md` | The prompt. A "read index" at the top says which sections to read for which kind of request. |
| `LEDGER.md` | The full rule list (about 500 rules; the ones marked `!` are critical). Each rule names the tests behind it. |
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

The results of every round are in `tests/prompt-v1/` to `tests/prompt-v1.9/`. Start with `RESULTS.md` in each folder.

## Known issues

None of these made a test fail. They are on the list for the next version.

1. **Scope-taken branch can loop.** When a new app's scope is taken, step 0 (Section 14.2, rule FLU-043) renames it to `<scope>_2`. It also says to query "the scope without its `_<n>`". That extra query is only meant for a shortened scope; for a plain `_2` it finds the original taken scope again. Do not cut the name again in that case.
2. **`now-sdk` without `-a` in the Fluent template.** The template README and the `transform` script in `package.json` run `now-sdk` with no `-a`, so they use your default alias. Add `-a <your alias>` if your default alias points somewhere else.
3. **Where `records.json` lives.** Section 6.1 says inside the project folder; the output rules say next to the answer. Check the `../` paths in the commands against where your copy is.
4. **A second rename.** Renaming a scope again (`_2` then `_3`) is not covered; change the scope string by hand with care.
5. **Saved command files hold the model's own folder paths.** Run `verify_readback.py` again in your own folder to get commands with your paths.

Smaller wording points are listed in `tests/prompt-v1.9/RESULTS.md`. Not tested yet: equal-width cards in a row, a Save in UI Builder after import, and a non-admin write through a broker in another scope.

## Size

The prompt is about 822 KB. It is too big to read whole in one go, so use the read index at the top.
