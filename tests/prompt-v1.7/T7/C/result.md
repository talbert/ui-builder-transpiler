# T7 path C (Fluent), result

**Status: PASS** (I, Q, R, B pass; S and N not run). No hand fix.

Tester run 2026-11-30, about 13:19 to 13:26 Denver time. dev435256, UI Builder 30.1.12, SDK 4.14.3. Every now-sdk command ran with `-a pdi`.

| Letter | Status | Note |
|---|---|---|
| I | PASS | `npm install`, `npx now-sdk build`: "Build completed successfully", `grep ERROR build.log` empty, no delete folder, 32 files. `npx now-sdk install -a pdi`: "Installation completed" (rollback context `de6f8bfe83749b10d6401665eeaad3e3`). syslog "Duplicate entry" in 15 min: 0 rows. `sys_metadata` in scope `f457a11695d2dd6c7b770824f3ddbb4a`: 32 rows, as the answer says. |
| Q | PASS | `verify_readback.py dist/built-records.json readback --alias pdi`: 16 commands, all with `-a pdi`; second run: 0 errors, 0 warnings, 1 note (V02: the role row is bound by name `itil`, instance id `282bf1fac6112285017366cb5f867469`). RESULT: clean. ACL `0d4953dfc19383a2e1568a63ead1d7ea`: `x.906694.uibm-n7.*`, active true, admin_overrides true, allow. |
| R | PASS | `/x/906694/uibm-n7/list`: the Lists tab shows the category "UIBM N7 Incidents" with "UIBM N7 Active incidents" (223 rows; the instance has 223 active incidents of 250). The page first opened on the "My Lists" tab (a list the admin saved earlier in another test), so I clicked "Lists". A click on INC0010186 ("UIBM N7 test C") opened `/x/906694/uibm-n7/record/incident/8730dbf683b49b10d6401665eeaad3e7` in a tab with the full incident form and Save. |
| B | PASS | `/now/builder/ui/edit/experience/3851c1789d264a888713aca9ebfbfa9d/707983d16d8e4f05a0df716055387be3/fd33768f313140e4b442f6cc82ae6e7b` opened the page "Record Default" after about 30 s. Banner: "Different application scope. The page is in UIBM N7 Fluent." with the button "Edit in original scope". No repair prompt, 2 warnings. I did not press Save. |
| S | not run | No natural change. The banner on path C is the one above. |
| N | not run | Not asked for T7. Access by impersonation is the final N step of the plan (testers do not impersonate). |

## Pre-flight (step 0 and 0b)
`sys_app` and `sys_scope` for `x_906694_uibm_n7` / "UIBM N7 Fluent": both empty (free). `sn_ui_builder` 30.1.12. Company code 906694. `itil` = `282bf1fac6112285017366cb5f867469` (global). Registry path `uibm-n7`: empty. Audience "UIBM N7 Agents": empty. All clear; the answer's table of cases was easy to follow.

## The answer's untested guesses and how they came out
- `Applicability()` has no `api_name` field: the install left it as the platform makes it; the read-back has no error for the audience. The list shows for admin. (Access by `itil` user: final N step.)
- The 7 `Workspace()` page properties have no `unique_name` and no `required_translations`: install and editor are fine.
- `check_page.py --copied` on the built page: 86 notes, 0 errors, RESULT clean, as the answer said.

## Prompt problems found
None in this run.

## Records left on the instance
App `f457a11695d2dd6c7b770824f3ddbb4a` "UIBM N7 Fluent" (32 rows). Incident INC0010186 "UIBM N7 test C" (`8730dbf683b49b10d6401665eeaad3e7`), made by the tester. This page is also the source record page of T7/A.
Added in the run folder: `project/install.log`, `project/readback/`, `project/rb_cmds.txt`, `project/target/` (made by the SDK).
