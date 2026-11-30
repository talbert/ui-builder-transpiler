# T5 path A result (UIBM P5 Responsive, update set XML)

**Status: FAIL (R).** I PASS, Q PASS, R FAIL (titles not shown; one hand fix), B not run on the unfixed row (run on T5/C, same JSON), S not run.
dev435256, admin, 2026-11-29 about 10:30 to 11:10 Denver.

## I
Retrieved set `a0e4a4899c757782b4c198d2f453f3fa`: Preview 0 problems, commit succeeded. Local update set `b6702dea83fc9710d6401665eeaad367`: 10 `sys_update_xml` rows, 12 log rows all Info.

## Q
`verify_readback.py` on the read-back: 0 errors, 0 warnings, clean.

## R
How I checked (the Chrome window was not resized): the wide layout in the page itself (tab 1512 px wide) and in an iframe 1200 px wide; the narrow layout in an iframe 375 px wide inside my own tab, both measured with `getBoundingClientRect` over the shadow DOM, plus `getComputedStyle` for padding.
- Wide: three cards side by side (x = 16, 515, 1013 at 1512 px; one row), each `padding` 16px, border visible. **But the titles "One", "Two", "Three" are not visible**: the `now-heading` elements are 0x0. Cause: each Container's `overrides.layout` has no `"version"`. **R = FAIL.**
- Narrow (375 px iframe): the cards stack (y = 68, 118, 168, one per row). So the `custom_ff_1` query with `flex-direction: column` works.
- **Hand fix 1** (for learning): PATCH `sys_ux_macroponent` `dad43de94cb64a08db1fd7d2577f6b5c` `composition`: added `"version": "3.1.0"` to the `overrides.layout` of the three Containers.
- After the fix, 1200 px: cards at x 16/409/803, 377x64 each, titles "One", "Two", "Three" visible. 375 px: cards stacked, titles visible, **but each card is only 34 px high and the 30 px heading overflows the card's bottom border** (the card has `flex: 1 1 0px`, which in the column query gives a height basis of 0). So on a phone the cards do not hold their text. That is a second defect of the model output (styles), seen only after the first fix.

## B
Not run on this row before the fix (my mistake in order). T5/C has the same JSON and was opened unfixed: no repair prompt, tree Body > Container 1 > "heading_1" > Heading 1 (extra group node, same symptom as T4/T6).

## Untested guesses
| Guess | Result |
|---|---|
| Flex row default + `custom_ff_1` query `flex-direction: column` | Worked (row wide, stacked at 375 px). |
| Card styles + 16px padding in node `styles.default` | Padding 16px computed on each Container: worked. |
| `flex: 1 1 0px`, `min-width: 0` | Equal widths on wide: worked. On narrow: cards collapse to padding height, text overflows. Did not work. |
| Container `overrides.layout` with only `default` | Did not work: children 0x0 until `version` was added. |
| `disable_auto_reflow` true on the screen | No visible effect on the result; stacking came from the query. |

## sys_ids created
The 10 rows of the plan table in `answer.md`; `sys_remote_update_set` `a0e4a4899c757782b4c198d2f453f3fa`; `sys_update_set` `b6702dea83fc9710d6401665eeaad367`.
