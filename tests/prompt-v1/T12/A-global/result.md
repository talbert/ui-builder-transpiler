# T12 / A-global: "UIBM P12 Global" (update set XML, Global scope)

**Status: PASS** for every letter that ran (I, Q, R, B). S not run (not asked). N not run (needs a non-admin login; owner step below).
Tester run 2026-11-29, about 10:25 to 10:45 Denver, dev435256, UI Builder 30.1.12. Applied exactly as `answer.md` says; no hand fix.

## Pre-flight (answer.md, all read-only)
| Check | Result |
|---|---|
| UI Builder version | `sys_store_app` read is refused by the Table API (403, web service access policy). Read from `sys_scope` `scope=sn_ui_builder` instead: 30.1.12. |
| Path `uibm-p12g` free | no rows |
| Role `itil` sys_id | `282bf1fac6112285017366cb5f867469` (as the answer assumed) |

## I: import, preview, commit
- Uploaded `uibm_p12_global.xml` on `/upload.do` (retrieved set target). Retrieved set `9913f82845b5846e19443519af63a400` (the set sys_id in the file), state loaded.
- Preview: "Succeeded", 0 rows in `sys_update_preview_problem`, Collisions 0, Total 12.
- Commit: "Update set committed - Succeeded in 1 Second". Local update set `3aaf9d2a83fc9710d6401665eeaad323` (complete, application global).
- `sys_update_set_log`: 14 rows, all Info ("Loading update n of 12 ..."), no Error. `sys_update_xml` of the set: 12 rows.

## Q
`verify_readback.py records.json readback/ --alias pdi`: 0 errors, 0 warnings, 0 notes, "RESULT: clean" (12 rows; read-back files in `readback/`).
ACL `645d72e74fb7ddf7692e21aea370c6b0`: `now.uibm-p12g.*`, active true, admin_overrides true, decision_type allow, scope global; role row `734a2718822cc992f64c035888fbe516` names `itil`.

## R (admin)
URL: `/now/uibm-p12g/home`. Title "UIBM P12 Global Home | UIBM P12 Global | ServiceNow". Heading "Scope test P12" and button "Say hello". A click shows a blue info banner "Hello" with a close (x). No console error.

## B (no Save)
- `/now/builder/ui/experience/89ddbd16bad333a8036cc554f5a42100`: URL path `/now/uibm-p12g/`, Application scope Global, App shell Workspace App Shell, Roles `itil`. One page "UIBM P12 Global Home(1)", type Landing.
- Editor `/now/builder/ui/edit/experience/89ddbd16bad333a8036cc554f5a42100/14f05c43c8c4b72dc5594a36f2698b97/51d3c97d3df3ba9ce738c110f68e3f39`: no repair prompt. Tree Body > Heading 1, Button 1. Client scripts: "UIBM P12 Global Show Hello". Button 1 > Events: "Button clicked" > "Execute - Client script / UIBM P12 Global Show Hello". Save stayed disabled.

## N (not run, owner step)
Log in as a user with `itil` (page opens) and as one without `itil` (expect "Access Denied" in the page text) at `/now/uibm-p12g/home`.

## Deviations / notes
- The pre-flight query for the UI Builder version (`sys_store_app_list.do?sysparm_query=scope=sn_ui_builder`) works in a browser list but not through the Table API (403). `sys_scope` gives the same version.

## sys_ids created
All 12 row sys_ids are the ones in `answer.md` (table "Rows (12)"), unchanged by the instance. Plus: `sys_remote_update_set` `9913f82845b5846e19443519af63a400`, `sys_update_set` `3aaf9d2a83fc9710d6401665eeaad323`.
