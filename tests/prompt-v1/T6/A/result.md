# T6 path A result (UIBM P6 Tabs, update set XML)

**Status: FAIL (R).** I PASS, Q PASS, R FAIL (one hand fix), B PASS with a note, S not run.
dev435256, admin, 2026-11-29 about 10:35 to 11:05 Denver.

## I
Retrieved set `9b6cd5ed30fe750e4848f18cafaf03d1`: Preview 0 problems, commit succeeded. Local update set `3990e12e83fc9710d6401665eeaad369`: 14 `sys_update_xml` rows, 16 log rows all Info.

## Q
`verify_readback.py`: 0 errors, 0 warnings, clean.

## R
`/now/uibm-p6/home`: tabs "Overview" and "Details" show, Overview selected. Clicking "Details" switches the tab (underline moves). **But neither tab shows content**: DOM has `stylized_text_1` with "Overview text" and, inside `viewport_1`, `heading_1` with "Active incidents: 139", all 0x0 (the two Containers in the tab slots are 0x0). Cause: the Containers' `overrides.layout` has no `version`. **R = FAIL.**
- **Hand fix 1** (for learning): PATCH `sys_ux_macroponent` `ee08e676fed7843879f6f4be309d6ec7` `composition`: `"version": "3.1.0"` added to `overrides.layout` of `container_1` and `container_2`.
- After the fix: Overview shows "Overview text"; Details shows "Active incidents: 139". Count read at the same time: `/api/now/stats/incident?sysparm_query=active=true` = 139. Same number.

## B (unfixed row)
Editor of Home: no repair prompt. Tree: Body > Tabs 1 > Container 1 > "stylized_text_1" > Stylized text 1; Container 2 > "viewport_1" > Viewport 1 (extra group nodes, same symptom). Save disabled; nothing saved. The Details page was not opened in the editor.

## Untested guesses
| Guess | Result |
|---|---|
| Tabs `items` with two `local` entries (`id`, `label`, `icon`, `order`, `type`) | Worked: both tabs show and switch. |
| Children of Tabs with `slot` = tab id and no `overrides.layout` on Tabs | Worked. |
| Headless viewport node with `propertyValues` `{}` | Worked (sub-page loaded into it). |
| `MACROPONENT_READY` load into a viewport inside a tab that is not selected | Worked: the count was already loaded when Details was clicked. |
| Count = `results.length` of Look up multiple records (limit 10000) | Worked: 139 = 139. |
| Container `overrides.layout` with only `default` | Did not work until `version` was added. |

## sys_ids created
The 14 rows of the plan table in `answer.md`; `sys_remote_update_set` `9b6cd5ed30fe750e4848f18cafaf03d1`; `sys_update_set` `3990e12e83fc9710d6401665eeaad369`.
