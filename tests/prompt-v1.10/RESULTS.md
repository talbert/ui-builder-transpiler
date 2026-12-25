# Prompt v1.10: two full rounds of the construct tests T1 to T14 (2026-12-24 and 2026-12-25)

Plans: `PLAN.md` (round 1), `round-2/PLAN.md` (round 2, stricter checks). Blind generation: a fresh model saw only the prompt, its tools and the request. A tester then applied each answer exactly as written on dev435256 (UI Builder 30.1.12) and checked it in desktop Chrome. T13 and T14 are new: a small game with a clock, points, an end window and, in T13, saved scores with a list and a chart.

| Test | Round 1, path A | Round 1, path C | Round 2, path A | Round 2, path C |
|---|---|---|---|---|
| T1 Hello page | PASS | PASS | PASS | PASS |
| T1 with the scope taken | | PASS | | PASS |
| T1 with only the name taken | | PASS | | PASS |
| T2 Counter | PASS | PASS | PASS | PASS |
| T3 Incident list and detail | PASS | PASS | PASS | PASS |
| **T4 Create form in a modal** | **PARTIAL** | **PARTIAL** | PASS | PASS |
| T5 Responsive cards | PASS | PASS | PASS | PASS |
| T6 Tabs and a sub-page | PASS | PASS | PASS | PASS |
| T7 Workspace | PASS | PASS | PASS | PASS |
| T8 Form button | PASS | PASS | PASS | PASS |
| T9 Theme for one experience | PASS | PASS | PASS | PASS |
| T10 Access | PASS | PASS | PASS | PASS |
| T11 Change an existing page | PASS | PASS | PASS | PASS |
| T12 Global / named / scoped / Fluent | PASS / PASS / PASS | PASS | PASS / PASS / PASS | PASS |
| **T13 Small game with saved scores** | | **PARTIAL** | | PASS |
| T14 Small game, no scores | not run again | | PASS | |

Round 1: 29 runs, 26 pass, 3 partial. Round 2: 30 runs, 30 pass. No hand fix in either round. Check S (a Save in UI Builder) was not run.

An earlier pair of T13 and T14, from a first draft of the prompt, also ran and passed the checks of that day (`results-T13-T14.md`). It is not in the counts above.

## Access checks with other users

- Round 1: 30 of 30 (`results-N.md`).
- Round 2: 32 of 32 (`round-2/results-N.md`).

## The two faults of round 1

The prompt was at fault in both. A probe (`PROBE-K30/result.md`) found the causes, and round 2 checked the fixes with stricter steps.

1. **Deleted text was still saved (T4, both paths).** A required field that the user empties sends no change event, so the page kept the old text. Fix: `manageInvalid` true and `invalid` false (STATE-006!, check CP58). Version 1.9 has this fault too.
2. **Old points in the end window (T13).** A window that a script closes puts its old texts back. Fix: `preserveState` true in the request that opens it (EVT-027). In round 2 the two games were played 17 times, seven games in a row in one and six in the other, and the points were right each time.

## Changes after round 2

The page tests did not run again after these. The tool tests did (221 passed, 0 failed).

- 32 small word edits from a separate check of all answers: contradictions, missing quotes in commands, wrong order of steps.
- Three details that round 2 proved: reload when the Commit button is missing, a true count inside a tab, the size of the prompt.
- Two facts from the game Pondlight: the first-visit tour takes the focus, and a plain player can save a replay.

## Known issues

None of these made a run fail.

1. A window that opens and closes through one event (needed for a create form) is described in words only. The full JSON is printed only for the version with two events. A builder must put it together by hand; round 1 ran such a window, but the text does not show it.
2. A page that shows one record says nothing when the record does not exist or the user may not read it: the user sees empty values. There is no tested pattern for a message there.
3. A list of the newest records gets old when other people add records. The prompt only covers records that another page of the same app changes. The user must reload the page.
4. A page that lists saved rows can miss the newest one when the user goes there while the save is still running. No tested way to wait for the save.
5. The insert from an app with its own scope was tested only as an administrator and only with the permissive access setting. Nobody knows if a user with only the itil role can save, or what the strict setting does.
6. On path A it is not known what an import does with a new role whose name already exists. On path C the row is dropped with no message. The answer must tell the user to stop when the name is taken.
7. A form button for only one workspace on path A needs four extra rows. They are named, but no path A template prints them. A button that runs a client script on path C has no template of its own either; the builder must combine two.
8. To make a workspace on path A, the builder must first build a small throwaway Fluent project and take the record page from it. The prompt names this way, but gives no steps, no name for the project and no clean-up.
9. A second change of a page on path A: when the first change file held only the changed rows, the current state is spread over two files, but the tool takes only one earlier file. No tested way for a third change that touches rows of both.
10. Cards of equal width in a row that go into one column on a phone have no tested form. The prompt says so. It also names a setting for the editor's column controls (scratchPad.uib.layout.columnSection) without showing its value.
11. For a named app in the global scope, the update set tool always writes the package source as global. For an app that was made on the instance the real source is the app's own id. The effect was not tested. No ready command is given to change the source in the property names.
12. For an app that already exists, the version 0.0.1 is only a guess. The prompt makes the check and the rebuild a required step.
13. The count of records has two ways and no default: a look-up that stops at 1000, or a true count. The full data entry of the true count is described in words only, and it was not tested for a user who is not an administrator.
14. A theme for one app can set the colour of the header bar, but no setting for the colour of its text is known. The prompt does not say either what the header of the portal shell shows. In round 1 no text or icon was visible in it.
15. No tested component shows a field of a looked-up record as a label with its value. The component was tested only with fixed text.
16. A list row with two values side by side (player and score) has no tested shape, and a list cannot get a second sort field, so equal scores have no fixed order.
17. Messages on a form: there is no tested way to remove an old red message after a good save, no rule for a text that is too long, and no word on whether the red message can be seen while the window is open.
18. The place of a form button after Save has no number: no text gives the order value of Save. The two templates use 100 and 510. The button can land in the overflow menu.
19. A workspace with no list menu: the prompt does not say how users then reach a record, or whether the List icon should go.
20. The default space of 16px at the edge of a page is meant for whole pages. For a sub-page inside a tab it can add up with the space of the tab. No rule, not tested.
21. When the wanted name of a new app is taken, the prompt says to change it in now.config.json, but prints no command, and it does not print the second check with the new values. A scope string that was shortened to fit 18 characters was never installed.
22. The steps for a change on path C do not check that the new files fit a project that the user renamed earlier: they could put the old names back. There is no copy command either.
23. The example that reads a chart again uses the filter active=true. A table of your own may have no such field; put your own filter there.
24. The audience row for a page version that only some roles see is described in words only. The nearest full row is in the list menu template.
25. When the user names no columns or no category for a workspace list, the prompt says only to ask. There is no default when nobody can be asked.
26. A button with only a sign as its label (+ or -) has no rule for a name that a screen reader can say.
27. Small points of comfort: the reading table does not lead a simple page to the message pattern, or a path A theme to the rows in Section 4.9; Section 16 is too long for one read; the notes ask for the text 'A8: none given', which a user cannot understand; the keys in the template are not sorted as the editor sorts them; the update set tool counts a note but does not print it; the button style for a page with one button has no default; it is not said whether to switch the current application before an import into a scoped app.

Also seen in the runs:

- The red message of an earlier empty Save stays beside the green one after a good Save.
- In the score list of T13 the rows have no space and no line: a Container that is a direct child of a Repeater with no layout draws as `display` `inline`. Possible cures, not tested: a layout on the Repeater, or `display` `block` on the Container.
- A page has no loading sign while a record is read.
- An answer for a change on path A does not say that the checker needs `--target-rows` when the file holds only the changed rows. Without it the checker gives two false errors.
- An answer for a change on path C keeps no copy of the old files.

Not tested: Safari, Firefox, a real phone, a screen reader, a Save in UI Builder after an import.
