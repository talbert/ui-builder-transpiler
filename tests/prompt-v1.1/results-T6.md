# Prompt v1.1 rerun T6 (Tabs and a sub-page): results (2026-11-29)

dev435256, UI Builder 30.1.12, admin, about 15:03 to 15:12 Denver. Path A: `upload.do` (with `sysparm_target=sys_remote_update_set`), Preview, Commit. Path C: `npm install`, `npx now-sdk build -a pdi`, `npx now-sdk install -a pdi`. Q by `prompt/tools/verify_readback.py`. Details in `T6/A/result.md` and `T6/C/result.md`.

## Summary

| Run | I | Q | R | B | S | N | Status | One line |
|---|---|---|---|---|---|---|---|---|
| T6/A | PASS | PASS | PASS | PASS (note) | not run | n/a | PASS | Preview 0 problems, 14 rows, log all Info. Tabs switch both ways; "Overview text"; Details "Active incidents: 145" = live count 145. |
| T6/C | PASS | PASS | PASS | PASS (note) | not run (14.3) | n/a | PASS | Build/install clean, 16 rows, read-back clean. Tabs switch; "Overview text"; "Active incidents: 144" = live count 144. |

v1.0 had R FAIL on both (Container `overrides.layout` with no `version`). The v1.1 answers write `"version": "3.1.0"` on each Container `overrides.layout`, and the content now shows. No hand fix on either run.

B note: the answers' editor URLs put the route **name** (`home`, `details`) in the middle. That URL sends UI Builder to the experience overview, not the page editor. With the route **sys_id** the editor opens with no repair prompt, the tree is Tabs 1 > Container 1 > Heading 1, Container 2 > Viewport 1, and there is no extra group node.

## Prompt problems found

| # | Problem | Prompt section | Runs |
|---|---|---|---|
| T6-1 | `/now/builder/ui/edit/experience/<registry>/<route>/<screen>`: say `<route>` = `sys_ux_app_route` sys_id, and print a filled example. A route name drops the user on the experience overview. | CHECKS_AFTER_APPLY editor row (~line 1892), EXP-015 | T6/A, T6/C |
| T6-2 | The Tabs pattern says the sub-page is "already loaded when the tab opens". With a correct Container layout, the `now-uxf-viewport` in the not-selected tab is not in the DOM before the tab is selected; the count shows about 0.25 s after the click. (The v1.0 runs saw the text in the hidden tab only because the broken layout rendered all children at 0 x 0.) | Pattern table row "Tabs and a sub-page" (~line 245), P62/P63, OVL-011 | T6/A, T6/C |
| T6-3 | Pre-flight for `sys_ux_event`: the name is in `event_name`, not `name`. Small. | 14.x pre-flight | T6/A |

## Platform facts seen
- Tabs component (30.1.12): only the selected tab's slot content is mounted at first; after a tab was shown once, its content stays in the DOM at 0 x 0 when another tab is selected.
- A viewport-load request sent on the page's `MACROPONENT_READY` for a viewport that is not mounted yet still takes effect: the sub-page shows when the tab with the viewport is first selected.
- `upload.do?sysparm_referring_url=sys_remote_update_set_list.do` without `sysparm_target=sys_remote_update_set` says "File uploaded" but makes no retrieved set and no row (tester method, not an answer problem).

## Records left on the instance
T6/A: the 14 rows of `T6/A/answer.md`, retrieved set `33c67a89f09ac602c9450b3fd96a4b55`, local set `cacedaae8338d710d6401665eeaad340`.
T6/C: app `5c75668d16f25fa7278a7c12ece31347` (16 rows), rollback context `3ebdde2a83f4d710d6401665eeaad3d5`.
No incident was written. The session's current application and update set were not changed.
