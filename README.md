# UI Builder Transpiler

A prompt that lets a language model write ServiceNow UI Builder pages from a plain description, as records you can import or install. The research behind it is here too: a detailed monograph about UI Builder, two catalogues and the tests.

**Version 1.10** (2026-12-25) is in `prompt/`. In its last test round it passed all 30 runs with no hand fix, and two of those runs are a small playable game that a fresh model wrote from the prompt alone. It still has known small problems; its README lists them.

This is an independent, personal project. It is not affiliated with ServiceNow, and ServiceNow does not endorse or support it. Its author is not currently affiliated with ServiceNow. "ServiceNow", "UI Builder", "Next Experience" and "Workspace" are trademarks of ServiceNow, Inc.

**Use it at your own risk.** Read [DISCLAIMER.md](DISCLAIMER.md) before you use anything here.

## What is here

- **The monograph** (`monograph/`). A long, detailed book about UI Builder, configurable workspaces and Next Experience. It goes table by table and field by field. It describes the JSON that UI Builder stores, how records point at each other, and what the builder writes when you save.
- **The component catalogue** (Appendix E). What UI Builder writes for each component in its toolbox.
- **The handler catalogue** (section 6.11.13). The event handlers a page can use.
- **The tests** (`tests/uibt/`). Each test has a `result.md` that says what was done on the instance and what came back. The chapters cite these results.
- **Diagrams and screenshots** (`diagrams/`, `images/`).
- **Scripts** (`scripts/`) that build the book and generate some appendices.
- **The prompt** (`prompt/`). Version 1.10, with its rule list and its tools. Its README says how to use it. The test results are in `tests/prompt-v1/` to `tests/prompt-v1.10/`.

## Where the facts come from

- Tests on a personal ServiceNow developer instance. No employer or customer instance was used.
- Hundreds of public videos about UI Builder. Appendix B lists them with links.
- ServiceNow's Fluent SDK, and public repositories on GitHub. Appendix D lists them.

When a video and a test disagree, the book follows the test.

## The finding that makes a transpiler possible

ServiceNow's Fluent SDK can create a workspace, its menus and its audiences from code. Nothing in the SDK describes what is on a page. The tests show that a full page can still be written three ways: through the REST Table API, as update-set XML, and as Fluent `Record()` rows. Chapter 18 explains this and collects the notes that the prompt was made from.

## Reading the book

The chapters are Markdown files in `monograph/`, and GitHub shows them directly. To build the single-file HTML version, you need `pandoc` and `graphviz`:

```
zsh scripts/build.sh
```

Some appendix generators read raw data from the instance that is not published here. They are kept as a record of how the appendices were made.

## Related projects

[Ops Floor](https://github.com/talbert/ops-floor): a whole game about IT service management, built from native UI Builder parts. Version 1.10 of the prompt holds what that build taught.

[Flow Designer Transpiler](https://github.com/talbert/flow-designer-transpiler): the same idea for Flow Designer flows. That prompt exists and is tested.

## Words used here

- **UI Builder:** ServiceNow's visual editor for pages in Next Experience.
- **Next Experience:** ServiceNow's current user interface. Its earlier name was Polaris. The book has a section on the names.
- **Macroponent:** the record that holds a page or a component, with its contents stored as JSON.
- **Update set:** a file of changes that you move from one ServiceNow instance to another.
- **Transpiler:** here, a prompt that turns one kind of description into another kind of artefact.

## How to help

Corrections from other releases help most. Say which release and patch, what you did and what the instance did. Before you commit, turn on the local check:

```
git config core.hooksPath .githooks
```

It stops a commit that holds home folder paths, unknown instance names, user names, work-item numbers or credentials. Do not send anything from an instance that belongs to your employer or a customer.

## Credits

Research and writing by Anthropic's Claude models, Claude Fable 5.2, Claude Opus 5.5 and Claude Opus 5.6, with research agents, for Craig Talbert, who directed the work.

## Licence

- The book, the documents and the test write-ups: [CC BY-SA 4.0](LICENSE).
- The source code: [MIT](LICENSE-MIT).
- ServiceNow's names, identifiers and short quotations remain ServiceNow's. Video titles and links remain their owners'. See [LICENSING.md](LICENSING.md).
