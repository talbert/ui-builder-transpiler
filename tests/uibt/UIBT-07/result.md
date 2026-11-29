# UIBT-07: variant with an audience

**Status: PASS.** Letters Q and R (as three users) ran. I, B, S, F not run.
Run on 2026-11-28 about 02:20 to 03:00 Denver time on dev435256 (UI Builder 30.1.12), batch F-access. Impersonation: `POST /api/now/ui/impersonate/<sys_id>` from the test tab; every run ended with `POST /api/now/ui/impersonate/<admin sys_id>` and a check that `gs.getUserID()` is `admin` again (it was, each time).

## What was written (Table API, Global)
`writes.js` (this folder) is the exact script that ran. It copies the 10 rows of "UIBM Gen C" to "UIBM T07" (path `uibm-t07`, no own route ACL) and adds:
| Table | sys_id | Content |
|---|---|---|
| `sys_ux_macroponent` | `35723ffab94b338fb074a31e1fb0e6e2` | "UIBM T07 Home audience": copy of the page, heading text "AUDIENCE variant clicks: " |
| `sys_ux_screen` | `43736b7bfa90826a1709836f6ccf284a` | "UIBM T07 Home audience", same `screen_type` as the default variant, `order` = `-10` |
| `sys_ux_applicability` | `767d856ade0202683f97ef21c2187ae9` | "UIBM T07 Audience", `role_names` = `uibm_t07_role`, `roles` empty, `active` true |
| `sys_ux_applicability_m2m_screen` | `a52255dd9a373f81742ed0fa8215ffae` | `screen` = the audience screen, `applicability` = the audience, `order` 0, `active` true |
Default variant: screen `6e0476b0543c86273fc718406a90d7e3` (`order` 0), macroponent `c1326343c63291908e25127e12c605f1`. Experience: app config `550d4d621b316a038f5ba00ade66a75b`, registry `597c82cbd99ea0e82babec9a67accd9f`, screen type `f62f99834412516aab671368e20be49b`, route `aaecffbf2b09cb529a2fb73108a3cc95`, client script `b7f9612e4bb50e6d1ecbdaab59e2d13d`, page properties `d45f7bcadf1436ddfcc17baac4ccbc57` and `e47c1ca2cc00366c6c3175af7bc5045d`, test values `00b498d87a36585d90c3dafade76fe04`.
Both test users got `canvas_user` (the page has no own route ACL, see UIBT-09). `uibm.t07.with` also has `uibm_t07_role`.

## Q
All inserts answered 201. Rows as stored: `rows-after-insert.json`. The instance filled `sys_ux_applicability.api_name` = `global.UIBM T07 Audience`, `sys_domain` = `global`, `sys_domain_path` = `/`.

## R: `/now/uibm-t07/home`
| User | Heading shown | Variant |
|---|---|---|
| `uibm.t07.with` (`uibm_t07_role` + `canvas_user`) | "AUDIENCE variant clicks: 0" | audience variant (order -10) |
| `uibm.t07.without` (`canvas_user` only) | "Clicks: 0" | default variant (order 0) |
| `admin` | "AUDIENCE variant clicks: 0" | audience variant. Admin passes a role audience without having the role. |
Page 200, API calls 200 for all three.

## What this proves
- An audience row with `role_names` (no `roles` list) plus one m2m row is enough. The variant with the lower `order` is tried first; a user outside its audience falls through to the next variant.
- 18.13.6 row UIBT-07 "NOT STARTED" is now PASS. Rule "lowest order first" (18.7.9) holds here.
