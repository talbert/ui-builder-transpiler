# UIBM K30 Probe: two fixes found by experiment

Run 2026-12-25, about 00:03 to 00:22 Denver time. dev435256, UI Builder 30.1.12, admin, own Chrome tab. Every now-sdk command that reads or writes the instance had `-a pdi`.
App "UIBM K30 Probe", scope `x_906694_uibm_k30`, scopeId `d729632ae1fafabb68e57df3881cfcaa`, SDK 4.14.3, 2 installs, 29 rows, no "Duplicate entry" in syslog, no console error seen on the pages where I looked (form, game).
Pages: `/x/906694/uibm-k30/form` (each variant in its own Custom modal), `/inline` (the same fields on the page), `/game`.
`check_page.py` gives CP17 errors for the `result_<v>` modals. They are false here: the probe script builds the `modalId` text from a number, so the tool cannot see it.

## Fault 1, the form: result
**Winner: variant f.** Keep `required` true and the one mapping `VALUE_SET` to the state. Add two properties: `manageInvalid` true and `invalid` false. The same two properties fix Textarea.

"Sent" is the text that Save would send. Expected: `<one>(refused)(refused)(refused)<six>(refused)<abcdXef>(refused)(refused)<eight><nine>`. Real keys and real clicks. Save was always pressed at once after the last key, with no pause.

| Case | a: v1.10, VALUE_SET | b: VALUE_SET + INPUT | c: INPUT only | d: VALUE_SET + INVALID_SET | e: INVALID_SET only | **f: VALUE_SET, manageInvalid** | g: required false | h: all three events |
|---|---|---|---|---|---|---|---|---|
| Type, Save at once by mouse | ok | ok | **FAIL**, good text refused | ok | ok | ok | ok (as "six") | ok |
| Type, delete all by keys, Save | ok | not run | not run | ok | ok | ok | ok | not run |
| Type, wait 1 s, delete all, Save | ok | **FAIL**, sends "three" | not run | ok | ok | ok | ok | ok |
| Type, leave, come back, delete, leave, Save | **FAIL**, sends "four" | not run | not run | ok | ok | ok | ok | not run |
| Type, leave, come back, delete, Save | **FAIL**, sends "six" | not run | not run | not run | not run | ok (inline page) | not run | not run |
| Type, leave, delete, type other text, Save | not run | not run | not run | ok | ok | ok | ok | not run |
| Edit in the middle, cursor | not run | not run | not run | ok | ok | ok, also after leaving and coming back | not run | ok, slow keys |
| Fast typing, 98 characters | not run | not run | not run | not run | not run | ok, no letter lost | not run | not run |
| Cut, Save (empty), paste, Save | not run | not run | not run | ok | ok | ok | not run | not run |
| Spaces only | not run | not run | not run | ok | ok | ok | not run | not run |
| Type, close with X, open: empty, Save | not run | not run | not run | ok | ok | ok | not run | not run |
| Save pressed twice (double click) | not run | not run | not run | ok, one | ok, one | ok, one | not run | not run |
| Same form on the page, no modal | "Field is required" shows after a good Save | not run | not run | an empty Save is refused | not run | ok: Save, empty Save, same text again with double click, delete, Tab and Return | not run | not run |

Textarea in the modal:

| Case | ta: v1.10 | td: + INVALID_SET | te: INVALID_SET only | **tf: manageInvalid** |
|---|---|---|---|---|
| Type, wait, delete, Save | not run | ok | not run | ok |
| Type, leave, delete, leave, Save | **FAIL**, sends "four" | ok | ok | ok |
| Spaces only | not run | ok | not run | ok |
| Type other text, double click on Save | not run | ok, one | ok, one | ok, one |
| X, open, empty Save | not run | ok | not run | ok |

Why f and not d, e or g, which also stop the fault: with f the red line "Field is required" never appears, so Save does not move while the user presses it (it moves about 12 px in the modal, 25 px on the page), and a form that stays open does not turn red after a good Save. The star stays (g has none). One event, one mapping.

## Fault 2, the end window: result
**Winner: variant 7.** Send `preserveState: true` with the request that opens the window. Nothing else changes: Play again still calls `resultWindow(false)` and then `start()`.

14 games in a row for each variant and each pause, points 2, 0, 0, 1, 1, then X and Start: 0, 0, then Play again twice within 30 ms: 2, 0, then X and Start after 20 ms: 3, 0, then 5, 5, 0. These presses came from a script in the page (`button.click()`). Variants 1, 7 and 10 were also played with real clicks: 1 failed, 7 (6 games) and 10 (2 games) were right.

| Variant | Pause 700 ms | Pause 130 ms |
|---|---|---|
| 1. v1.10: close and start in one run | **FAIL**, 4 of 14 wrong (0 points shows 2 or 5) | **FAIL**, 4 of 14 |
| 2. Own end text, written just before the open | 14 of 14 | 14 of 14 |
| 3. Own end text, written by the page event that opens | 14 of 14 | 14 of 14 |
| 4. Start from a 0 ms timer | 14 of 14 | **FAIL**, 3 of 14 wrong |
| 5. Start from a 600 ms timer | 14 of 14 | not run |
| 6. Start on `CANVAS_MODAL#CLOSED` | 14 of 14 | 14 of 14 |
| **7. As 1, with `preserveState` true** | 14 of 14 | 14 of 14 |
| 8. Points in `headerLabel` | 14 of 14 | 14 of 14 |
| 9. As 2, with `preserveState` true | 14 of 14 | 14 of 14 |
| 10. As 7, opened by form 1 (handled page event) | 14 of 14 | 14 of 14 |

## Platform facts
Read in the source of the components that the instance serves (`/uxab/nds-bundle.jsdbx`, `/uxab/shell-bundle.jsdbx`), and seen in the events unless marked.
1. When the user leaves an Input, it sends `INVALID_SET` (`value` = is it invalid, `fieldValue` = the text) each time, then `VALUE_SET` only when its property `invalid` is false **and** the text is not the present `value`. A required empty field is invalid, so no `VALUE_SET`.
2. With `manageInvalid` true the component does not set `invalid` itself, so `VALUE_SET` comes also with `""`.
3. `INPUT` comes 250 ms after the last key. A Save pressed sooner sees the old state. So `INPUT` alone is never enough.
4. Textarea has the same rule and the same 250 ms. It sends `VALUE_SET` each time the user leaves it, also with no change. Input URL and Input password have the rule of point 1 (source only).
5. A Custom modal copies all properties of every component inside it when it opens, and **puts them back when it closes**, unless the open request has `preserveState` true. This is the cause of fault 2: the new 0 was written, then the close put the old text back; the state stayed 0, so nothing was sent again. It is also why an Input is empty when the modal opens again while the state keeps the text.
6. The code reads `preserveState` only from the open request (source only; variants 7 and 10 sent it in both).
7. `sn_uxf_page.CANVAS_MODAL#CLOSED` fires on the Custom modal node, also when a script closed it.

## Unknown
- `invalid` set to true by the page together with `manageInvalid` true: by the source `VALUE_SET` then stops again. Not tested. So never bind `invalid` to a "please fill this" state.
- With `manageInvalid` true a text that breaks `pattern`, `minlength` or the type also comes as `VALUE_SET` (source only). The Save script must check it.
- A slow press of the mouse on Save while the red line moves it (variants a, d, e): not tested.
- The real create of an incident with variant f, and a real game with a clock and a saved score with variant 7: not run. The probe had a 400 ms timer in place of the server, and a button in place of the end of the clock.
- `preserveState` true on a modal with a form: not tested. The form modal here opened with `null`.
- Other browsers, touch, an input method (IME): not run.

## Files
`gen.py` (with `variants.py`, `game.py`, `ids.json`) writes `project/records.json`; `build.sh` builds and installs (it names the scratch folder of this run: change the path first). `node_modules`, `dist`, `target` are not kept. The app stays on the instance. No update set or application was changed, no incident was made. The clipboard of the Mac was used for the paste test (it held "eight").
