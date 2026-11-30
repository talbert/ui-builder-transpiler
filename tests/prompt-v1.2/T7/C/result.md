# T7 path C (Fluent) result, prompt v1.2

**Status: PASS.** I PASS, Q PASS, R PASS, B PASS, S not run (banner recorded), N not asked.
dev435256, UI Builder 30.1.12, admin. 2026-11-29, about 19:21 to 19:30 Denver. SDK 4.14.3 (from the project's `node_modules`), alias `pdi`.

## Pre-flight (read-only, all as the answer expects)
| Check | Result |
|---|---|
| UI Builder version | 30.1.12 |
| Company code | 906694 |
| Path `uibm-v7` free | no row at all (before the install) |
| Scope `x_906694_uibm_v7` new | no row |
| Role `itil` | one row, `282bf1fac6112285017366cb5f867469` |
| Names `UIBM V7` (list menu config, audience) | no row |

## I (install)
`npm install`, `npx now-sdk build -a pdi`: "Build completed successfully", no `ERROR`, 32 files, no `author_elective_update` folder. `xml_to_records.py` then `check_page.py ../built.json --copied 197bfdb8b0e846cd98e54be04b03e194`: 0 errors, 0 warnings, RESULT clean (notes only). The record page id in the build was the one the answer names.
`npx now-sdk install -a pdi` (19:23 to 19:23:51): "Installation completed". App `2bfc6120767bdc7e44214d75d56ab2bd`. Rollback context `1c19d7ae83301b10d6401665eeaad382`.
No "Duplicate entry" in `syslog` (last 15 minutes). `sys_metadata` in the app: 32 rows (= files).

## Q (rows as written)
`verify_readback.py built.json readback/ --alias pdi`: 0 errors, 0 warnings, 1 note (V02: the ACL role row is bound by name to `itil` `282bf1fa…`), RESULT clean.
Spot checks as in the answer: ACL `e9fdef96…` `x.906694.uibm-v7.*`, read, active true, admin_overrides true, advanced false, allow; role row = `itil`. Registry: path `uibm-v7`, root `c276387c…`, parent_app `c86a62e2…`, admin_panel `18cca48d…`, active. `sys_ux_list` `3cc51b3c…` as written; one active audience link to `0e3e6ebf…`; `listConfigId` = `5cc30a0d…`.

## R (run time, admin)
- `/x/906694/uibm-v7/home`: "You don't have any dashboards yet"; side navigation Home and List.
- List: the page first opened on the admin's "My Lists" tab (a personal list from another test). Tab "Lists": category "UIBM V7 Incidents" > "UIBM V7 Active incidents". The list showed 169 active incidents, columns Number, Short description, Priority, State.
- Click on INC0010133 ("UIBM V8 test C"): tab opened at `/x/906694/uibm-v7/record/incident/5ab9d3e283701b10d6401665eeaad31d` with the full form and Save. Fast (under 8 s).
- Used also as a T8 negative check: no "UIBM V8 Ping" in the action bar or in the "More actions" menu here.

## B (editor, read-only)
`/now/builder/ui/edit/experience/789a7b44…/5c315e3b…/a456b53b…` (route **sys_id**, as the answer writes now): "Record Default" opened in under 30 s, no repair prompt, 2 warnings, Save disabled. No Save pressed.

## S
Not run (path C; the answer says skip). **Editor banner:** "Different application scope. The page is in UIBM V7 Fluent." with a button "Edit in original scope". (The v1.2 T4/C run saw "Private application scope ... can't be edited" with no link; see the summary file.)

## N
Not asked for T7. Access checks by impersonation not run (testers do not impersonate).

## The answer's untested guesses
| Guess | Result |
|---|---|
| `Workspace()` record page stock forms (empty `schema_version`, flat styles) are only notes | Confirmed: check clean, page works. |
| Stock names "Record Default" etc. | As said; the editor shows "Record Default". |
| No `unique_name` on page properties is fine | Confirmed: read-back clean, runtime fine. |
| `Acl()` defaults | Confirmed (true, true, false, allow). |
| First open 40 to 90 s | Runtime under 8 s; editor under 30 s. |
| Non-admin `itil` list check | Not run (no impersonation). |

## Hand fixes
None.

## Prompt problems found
None new for this run.

## sys_ids and files
App `2bfc6120767bdc7e44214d75d56ab2bd` (32 rows, ids in `built.json`). Incidents made for T7/T8: INC0010133 `5ab9d3e283701b10d6401665eeaad31d` ("UIBM V8 test C"), INC0010134 `1eb993e283701b10d6401665eeaad3ca` ("UIBM V8 test A"), INC0010135 `26b9d3e283701b10d6401665eeaad382` ("Other V8 test").
Added: `project/build.log` (rebuilt with `-a pdi`), `project/install.log`, `readback/`, `built.json` rewritten from the new build (same rows).
