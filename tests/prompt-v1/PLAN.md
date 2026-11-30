# Prompt v1.0 construct tests T1 to T12 (started 2026-11-29)

These tests check `prompt/ui_builder_prompt_v1.0.md` with real requests. Each test has two steps:

1. **Generate (blind).** A fresh model gets only the prompt file, the tools in `prompt/tools/`, and the request below. It writes its answer and its output files. It does not see the monograph, the earlier tests or the notes.
2. **Apply and check.** A tester applies the output on dev435256 exactly as the answer says, then runs the check letters (ch18 18.13.2): I import or install clean, Q rows as written, R runtime works, B opens in UI Builder with no repair, S a Save changes only what it should, N the negative case.

A test passes only from the model's own output, with no hand fixes. If a fix is needed, the tester records it, and the run counts as FAIL for that letter. The tester may then try the fix to learn more.

## Folder layout

`tests/prompt-v1/T<n>/A/` (path A, update set XML) and `tests/prompt-v1/T<n>/C/` (path C, Fluent):
- `answer.md`: the model's full answer (with its output blocks, notes, and the questions it would have asked).
- `records.json`: the record list, if the model made one.
- the output file: `*.xml` for path A, a Fluent project folder `project/` for path C.
- `result.md`: written by the tester.

## Facts given with every request (the answers to the prompt's "ask first" list)

- Target: a personal developer instance, UI Builder 30.1.12, Brazil family.
- Names start with "UIBM P<n>", URL paths `uibm-p<n>`.
- Path C: a new Fluent project with scope `x_906694_uibm_p<n>` and name "UIBM P<n> Fluent". The company code is 906694. (On path C the experience path is then `x/906694/...` as the platform makes it; follow the prompt.)
- Path A: Global scope unless the request says otherwise.
- Tables: only `incident`. Data the tests change: only incidents whose short description starts with "UIBM P<n>".
- Roles: as each request says.

## The requests

**T1. Hello page.** Make an experience "UIBM P1 Hello" at path `uibm-p1` with one page, "Home". The page shows a heading "Hello from P1". Users with the role `itil` may open it.

**T2. Counter.** Make an experience "UIBM P2 Counter" at path `uibm-p2`. Its page shows a number that starts at 0, and two buttons, "+" and "−", that add or take away 1. Users with `itil` may open it.

**T3. Incident list and detail.** Make an experience "UIBM P3 Incidents" at path `uibm-p3`. The first page shows the 10 newest active incidents as a list of cards, each with the number and the short description. A click on a card opens a second page that shows the number, short description and state of that incident. The second page gets the incident from the URL. Users with `itil` may open it.

**T4. Create form in a modal.** Make an experience "UIBM P4 Create" at path `uibm-p4`. The page has a button "New incident". It opens a modal with a short description field and a Save button. Save creates an incident with that short description and then shows a success message with the new number. Users with `itil` may open it. (Testers type short descriptions that start with "UIBM P4".)

**T5. Responsive cards.** Make an experience "UIBM P5 Responsive" at path `uibm-p5`. Its page shows three cards with the titles "One", "Two" and "Three". On a wide screen they sit side by side in one row. On a phone they stack, one per row. Each card has 16px of padding. Users with `itil` may open it.

**T6. Tabs and a sub-page.** Make an experience "UIBM P6 Tabs" at path `uibm-p6`. Its page has two tabs, "Overview" and "Details". Overview shows the text "Overview text". Details shows a sub-page that shows the number of active incidents, loaded when the sub-page opens. Users with `itil` may open it.

**T7. Workspace.** Make a workspace "UIBM P7 Workspace" at path `uibm-p7` for agents with the role `itil`. It has a list menu with one list, "UIBM P7 Active incidents" (active incidents). A click on a row opens the standard record page of the workspace.

**T8. Form button.** Make a workspace "UIBM P8 Workspace" at path `uibm-p8` for agents with `itil`, like T7 but with no list menu needed. On its incident record page, add a form button "UIBM P8 Ping". It shows only for incidents whose short description starts with "UIBM P8", and only in this workspace. A click shows an info message "Ping".

**T9. Theme for one experience.** Make an experience "UIBM P9 Themed" at path `uibm-p9` with one page that shows a heading "Themed page" and one button. Give this experience its own theme: primary color #00796B and header background #263238. The theme must apply to this experience only, never to the whole platform shell. Users with `itil` may open it.

**T10. Access.** Make a new role `uibm_p10_viewer`. Make an experience "UIBM P10 Restricted" at path `uibm-p10` that only users with that role (or admin) may open. Its page shows the heading "Viewer view". Users who also have `itil` see the heading "Agent view" instead (a second variant for them).

**T11. Change an existing page.** (Second wave, after T2 is applied.) Add a "Reset" button to the counter page of "UIBM P2 Counter" that sets the number back to 0. Path A gets the update set file of T2 as the current state; path C gets the T2 Fluent project. Keep everything else the same.

**T12. Same page in three scopes.** A page with a heading "Scope test P12" and a button that shows an info message "Hello". Make it as an experience in each of these:
- Global: "UIBM P12 Global", path `uibm-p12g` (path A).
- The named global app "UIBM Scope Test B GlobalApp" (sys_app `e50fc91ae89342c9bb1e4b6cf36f6751`, scope `global`): "UIBM P12 Named", path `uibm-p12b` (path A).
- The scoped app "UIBM Scope Test A" (sys_app `6388e0404f5e45199962da3ba184869c`, scope `x_906694_uibm_a`): "UIBM P12 Scoped", path `uibm-p12a` (path A).
- A new Fluent project (path C), scope `x_906694_uibm_p12`.
Users with `itil` may open each one.

## Paths per test

T1 to T10: paths A and C. T11: A and C (second wave). T12: three path A files and one path C project. 25 runs in all.
