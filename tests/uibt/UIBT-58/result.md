# UIBT-58 Experience-restricted list action

Status: **PASS** (Q, R, N ran; I not run), with one deviation from the plan

Files: `../UIBT-56/write-actions-stepA.js`, `records-readback.json`.

## Written
- `sys_declarative_action_assignment` "UIBM T58 List Action": model List, `table` = `incident`, `experience_restricted` = `true`, `record_selection_required` = `true`, `declarative_action_type` = `server_script` (script writes `description` only on a record whose short description starts with "UIBM T56").
- `sys_ux_action_config` "UIBM T58 Action Config", `sys_ux_m2m_action_assignment_action_config`, page property `actionConfigId` (the three "extra rows" of 18.6.6).

Deviation from the plan: the plan says "Set F with model List" (a UXF client action). The list page of the workspace is the platform page `2c08111d0fc21010036a83fa68767ef6`, which we may not change to handle our event. So the action is a server script. The tested feature is the experience restriction.

## Runtime
- `/now/uibm-t50/list`: button "UIBM T58 List Action" in the list header, disabled until a row is selected. With INC0010094 selected, a click ran the script: `incident.description` = "UIBM T58 ran at 2026-11-28 03:21:00" (UTC value from the script; 2026-11-27 20:21 Denver), `sys_mod_count` 1.
- N: `/now/uibm-globalapp/list` (same table, no action configuration) shows no such button.

## Deviations from the chapter
None for the three extra rows. No `sys_ux_form_action` or layout row is made for a List model action. `specificity` = 21.

## sys_ids
assignment `c7455df98bf743d8b1fdf418fadb5ec3`; action config `1d4f13050f3940ada5895777b3a45d64`; m2m `a63ab8d240f14cb5b2e75f603e8206ba`; property `290cbdfdbdea460dbb45bf6f358afe16`.
