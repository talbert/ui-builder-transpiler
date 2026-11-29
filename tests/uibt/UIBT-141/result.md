# UIBT-141 Workspace configuration ties

Status: **PASS** for view rules and form headers (Q, R ran). List configuration and ribbon: not run (see the end).

Run: 2026-11-28, about 16:40 to 17:20 Denver time. dev435256, user admin, Global scope, UI Builder 30.1.12. Writes by Table API from a classic page tab. Checks I (update set XML) and F (Fluent) not run. No impersonation: every part that needs a non-admin user is "needs a second user, not run".
Files: `notes-raw.md` (every body value sent and every observation, in run order), `records-readback.json` (the rows as stored, read with `now-sdk query -a pdi`; several JSON objects one after another).
Table `cmn_cost_center`, so that an open row touches no stock workspace. Workspace A = "UIBM T137 Workspace" with `viewRuleConfigId` and `headerConfigId`. Workspace B = "UIBM T141 Workspace B" (`uibm-t141b`) with neither property.

## Results
| Step | Workspace A (has both config properties) | Workspace B (has none) |
|---|---|---|
| 1. Tied rule (restricted, linked to A's configuration) and open rule (no workspace, `experience_restricted` = false), both order 100. Tied header (linked) and open header (not linked), both order 100 | tied view, tied header | **open view**; tied header (the older row) |
| 2. Open rule and open header get order 50 | tied view, tied header (no change) | open view, **open header** |
| 3. Tied rule and tied header set inactive | **open view**; default header (record display value), the open header is not used | - |

## Rules that follow
- A view rule with an empty `workspace` and `experience_restricted` = false is a fallback for every configurable workspace. A workspace with no `viewRuleConfigId` uses it. A workspace with a `viewRuleConfigId` uses it when none of its linked rules matches.
- A linked rule beats the open rule, also when the open rule has the lower `order`.
- A restricted rule (default `experience_restricted` = true) with a link row acts only in the workspace whose configuration links it.
- Form headers have no such flag. A workspace with a `headerConfigId` uses linked headers only and has no fallback. A workspace with no `headerConfigId` takes any active header of the table; the lowest `order` wins; at a tie the older row won (one sample).

## Open points
| Statement in the monograph | What the test showed | Settled |
|---|---|---|
| ch09 9.6.4: two `sn_sla` rules with no link row and `experience_restricted` = false; does every configurable workspace apply such a rule? | Yes, as a fallback (rules above) | yes |
| ch09 9.6.6: headers with no `workspace` and no link row; do they act as a fallback? | Only in a workspace with no `headerConfigId` | yes |
| ch09 9.6.9 and 9.15: run-time rule for ties (`specificity`, `order`, no configuration property) | No configuration property: answered for view rules and headers. `order`: lowest wins among headers. `specificity` and ties inside one configuration: not tested | partly |
| ch09 9.8.2: a row with an empty `workspace` and `experience_restricted` = false | Answered for `sysrule_view_workspace`. `sys_aw_ribbon_setting` not tested | partly |
| ch17c F-WSP-256: experience restricted view rule | Same result | yes |

## Not run
- "Two list configurations": no list table has `workspace` or `experience_restricted` (only `sysrule_view_workspace`, `sys_aw_ribbon_setting` and `sys_declarative_action_assignment` have the flag). A `sys_ux_list` is tied by its `configuration` alone (test UIBT-51).
- Ribbon settings.

## Final state
Tied rows active. Open rule and open header at order 50. sys_ids: `notes-raw.md`.
