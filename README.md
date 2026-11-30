# UI Builder Transpiler

> **Work in progress.** The first tested transpiler prompt (v1.3) is in `prompt/`. It passed all 27 construct test runs, but it is new and still has known small problems. This repository also holds the research it is built on: a detailed monograph about UI Builder, two catalogues and the tests behind them.

This project is building toward a prompt that lets a language model write ServiceNow UI Builder pages from a plain description, as records you can import. What is here now is the research it will stand on.

This is an independent, personal project. It is not affiliated with ServiceNow, and ServiceNow does not endorse or support it. Its author is not currently affiliated with ServiceNow. "ServiceNow", "UI Builder", "Next Experience" and "Workspace" are trademarks of ServiceNow, Inc.

**Use it at your own risk.** Read [DISCLAIMER.md](DISCLAIMER.md) before you use anything here.

## What is here

- **The monograph** (`monograph/`). A long, detailed book about UI Builder, configurable workspaces and Next Experience. It goes table by table and field by field. It describes the JSON that UI Builder stores, how records point at each other, and what the builder writes when you save.
- **The component catalogue** (Appendix E). What UI Builder writes for each component in its toolbox.
- **The handler catalogue** (section 6.11.13). The event handlers a page can use.
- **The tests** (`tests/uibt/`). Each test has a `result.md` that says what was done on the instance and what came back. The chapters cite these results.
- **Diagrams and screenshots** (`diagrams/`, `images/`).
- **Scripts** (`scripts/`) that build the book and generate some appendices.
- **The prompt** (`prompt/`). Version 1.3, with its rule list, its tools and the test results. Its README says how to use it.

## Where the facts come from

- Tests on a personal ServiceNow developer instance. No employer or customer instance was used.
- Hundreds of public videos about UI Builder. Appendix B lists them with links.
- ServiceNow's Fluent SDK, and public repositories on GitHub. Appendix D lists them.

When a video and a test disagree, the book follows the test.

## The finding that makes a transpiler possible

ServiceNow's Fluent SDK can create a workspace, its menus and its audiences from code. Nothing in the SDK describes what is on a page. The tests show that a full page can still be written three ways: through the REST Table API, as update-set XML, and as Fluent `Record()` rows. Chapter 18 explains this and collects the notes for the future prompt.

## Reading the book

The chapters are Markdown files in `monograph/`, and GitHub shows them directly. To build the single-file HTML version, you need `pandoc` and `graphviz`:

```
zsh scripts/build.sh
```

Some appendix generators read raw data from the instance that is not published here. They are kept as a record of how the appendices were made.

## Related project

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

Research and writing by Anthropic's Claude models, Claude Fable 5.2 and Claude Opus 5.5, with research agents, for Craig Talbert, who directed the work.

## Licence

- The book, the documents and the test write-ups: [CC BY-SA 4.0](LICENSE).
- The source code: [MIT](LICENSE-MIT).
- ServiceNow's names, identifiers and short quotations remain ServiceNow's. Video titles and links remain their owners'. See [LICENSING.md](LICENSING.md).
