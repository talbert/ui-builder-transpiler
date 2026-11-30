# Prompt v1.1 rerun T5: results (2026-11-29)

dev435256, UI Builder 30.1.12 (`sys_scope` `sn_ui_builder` version read by Table API), admin, about 15:03 to 15:10 Denver. Path A: upload (`upload.do` with `sysparm_target=sys_remote_update_set`), Preview, Commit. Path C: `npm install`, `now-sdk build -a pdi`, `now-sdk install -a pdi`. Q by the answers' read-back commands and `prompt/tools/verify_readback.py`. Details in `T5/A/result.md` and `T5/C/result.md`.

## Summary

| Run | I | Q | R | B | S | N | Status | One line |
|---|---|---|---|---|---|---|---|---|
| T5/A | PASS | PASS | PASS | PASS (note) | not run | n/a | PASS | Row on wide (cards 77.8/76.1/92.4 x 88 px), stacked at 375 px (375 x 88 each), padding 16px, titles visible. Editor: no extra group node. |
| T5/C | PASS | PASS | PASS | PASS (note) | not run | n/a | PASS | Same sizes as T5/A. 12 rows in scope, role bound to base `itil`. |

B note: the answers' editor URL with the route name (`.../<registry>/home/<screen>`) goes to the experience page, not the editor. With the `sys_ux_app_route` sys_id in the middle the editor opens.

## Open issue R2 (card size on a phone, equal width): settled for the v1.1 form
| Width | Cards (w x h, px) | Layout |
|---|---|---|
| 1512 and 1200 | 77.8 x 88, 76.1 x 88, 92.4 x 88 | one row, gap 16 |
| 375 | 375 x 88, three times | one per row, gap 16 |

- Height on the phone: sensible. The card keeps its wide height (54 heading + 32 padding + 2 border). The v1.0 collapse to 34 px came from `flex: 1 1 0px`; without it the column form works.
- Equal width in the row: **no**. Each card is as wide as its title. The request did not ask for it; both answers stated the limit and asked the question. A tested equal-width form that also stacks well is still missing (LAY-016, G26).
- Cards start at x = 0 (no outer page margin). Not asked for.

## Hand fixes
None.

## Prompt problems found
| # | Problem | Prompt section | Runs |
|---|---|---|---|
| P-1 | Editor URL in the checks uses the route name; it must use the `sys_ux_app_route` sys_id (`/now/builder/ui/edit/experience/<registry>/<app_route sys_id>/<screen>`). | CHECKS_AFTER_APPLY template, 14.4 | T5/A, T5/C |
| P-2 | No tested equal-width row-to-column form (only content-width cards are tested). | LAY-016, P06/P07, G26 | T5/A, T5/C |
| P-3 | (tester brief) `upload.do` without `sysparm_target=sys_remote_update_set` shows "File ... uploaded" but makes no retrieved set and no attachment. | tests PLAN | T5/A |

## Fixed since v1.0 (seen here)
- T-1 (`overrides.layout` without `version`): fixed in both outputs; titles show, no extra group node.
- T-2 (`flex: 1 1 0px` in the column): fixed; cards keep their height.
- T-4 (version pre-flight 403): `sys_scope` `scope=sn_ui_builder` works through the Table API.
- T-6 (`npx` for path A read-back): the path A answer gives a `--urls` browser form; I used `--alias pdi` from the C project instead.

## Records left on the instance
T5/A: 10 Global rows, retrieved set `cd9dfd51e6378a9e363a27d217784812`, local set `d74ed6ea8338d710d6401665eeaad354`. T5/C: app `7223addd35ccaf245fa7414eb8027537` (12 rows), rollback context `34bd9aa68338d710d6401665eeaad399`. No incident read or changed. Current application and update set of the session not changed.
