# T10 path C (Fluent, scope x_906694_uibm_h10), result

Tester run 2026-11-30, about 15:40 to 15:48 Denver. dev435256, UI Builder 30.1.12, admin. Admin checks only (no impersonation; the N step runs later). Path C was installed first (15:41:56), path A after it.

**Status: PASS (admin checks).** No hand fix.

| Letter | Status | Note |
|---|---|---|
| Pre-flight | PASS | Step 0 both empty (scope and name free). Company code 906694; UI Builder 30.1.12; no registry path `uibm-h10`; no ACL `x.906694.uibm-h10.*`; no role `x_906694_uibm_h10.viewer`; `itil` found; no audience "UIBM H10 Agents". |
| I | PASS | `npm install`; `npm run new-scope-id` (scopeId `cf1e9f51dfd7c079937b2dc34e8c0827`); `npx now-sdk build`: "Build completed successfully", no ERROR line; 17 files in `dist/app/update`; no `author_elective_update` folder; `check_page.py` on built rows clean. `npx now-sdk install -a pdi`: "Installation completed". Syslog "Duplicate entry" in the last 15 minutes: none. `sys_metadata` in the scope: 17 rows, as the answer says. |
| Q | PASS | `readback-commands.sh` then `verify_readback.py`: 0 errors, 0 warnings, 1 note (V02 on the ACL role row, expected, the answer says so). RESULT clean. |
| R (admin) | PASS | `/x/906694/uibm-h10/home` shows "Agent view", as the answer says admin gets. No console error. |
| B | PASS | Both editor URLs open with no repair prompt. Tree: Body > Heading 1, no extra group node. Default variant "Viewer view", agent variant "Agent view". No Save pressed. |
| S | not run | Banner in the editor: "Different application scope. The page is in UIBM H10 Fluent." with the button "Edit in original scope". |
| N | later | The final impersonation step. |

## Q details
- `sys_user_role` `ca9723b39cd444a7baf31c32ea74c3e0`: `x_906694_uibm_h10.viewer`, `suffix` viewer, scope = the app.
- `sys_security_acl` `3b7c0542710a40e3b918e22dd7da42b3`: `x.906694.uibm-h10.*`, type `ux_route`, `read`, active, `admin_overrides` true, `advanced` false, `decision_type` allow.
- `sys_security_acl_role` `b23e2abdca0544bd98e0d05de03ac6c9` (made by `Acl()`): role `ca9723b39cd444a7baf31c32ea74c3e0`, the new role.
- `sys_ux_screen`: agent `4c3db1da8b9f4ee2a43dbe74c9155198` order 100; default `99935f77303a439ca6ffed2375649ffe` order 200.
- `sys_ux_applicability` `fc6c4130d7cb4c889be65d07c74019b8`: `role_names` `itil`, `roles` empty, `api_name` `x_906694_uibm_h10.UIBM H10 Agents`: **stored as written**.
- `sys_ux_applicability_m2m_screen` `4d6684b69dbe44ab95f7e0bbba533472`: screen = agent variant, order 0, active.

The answer checks the route ACL rows (`sys_security_acl` and `sys_security_acl_role`), not the UI Builder Roles field (ACC-014!). `readback-commands.sh` has `-a pdi` in all 12 commands; no placeholder, no invented alias.

## For the N step
| Item | Value |
|---|---|
| Role | `x_906694_uibm_h10.viewer` (`ca9723b39cd444a7baf31c32ea74c3e0`) |
| Page URL | https://dev435256.service-now.com/x/906694/uibm-h10/home |
| Viewer-only user | "Viewer view" |
| Viewer + itil user | "Agent view" |
| itil-only or no-role user | Access Denied |
| admin | "Agent view" (seen) |

## The answer's untested guesses and how they came out
- A new `sys_user_role` by `Record()` with a scope-prefixed name: stored with the name as written, under the given sys_id, in the app scope. Confirmed.
- `Acl()` binds its role row to the new role's sys_id: confirmed (`b23e2abd...` points to `ca9723b3...`).
- 17 files in `dist/app/update` and 17 rows on the instance: confirmed.
- Admin sees "Agent view": confirmed.
- The shortened scope of the "scope taken" branch (`x_906694_uib_h10_2`): not tested (step 0 was empty).

## Hand fixes
None. (Adding `-a pdi` is not a hand fix; the answer already has it everywhere.)

## Prompt problems found
None.

## Records left on the instance
App `cf1e9f51dfd7c079937b2dc34e8c0827` "UIBM H10 Fluent" with 17 rows; rollback context `79ef6bfe837c9b10d6401665eeaad3a5`. No incident touched. Added in this folder: `readback/`, `project/build.log`, `project/install.log`, `project/dist/`; `now.config.json` now holds the real scopeId. `node_modules` deleted after the run.

## After reading gen-notes.md
The generator listed 10 unclear places. What this run shows about them:
- Item 1 (role name form in a scoped app is not stated): writing the full name `x_906694_uibm_h10.viewer` with `suffix` `viewer` in `Record()` gives one role with that exact name in the app scope. It works; the prompt should state this form (Section 3.8, 6.3, FLU-042).
- Item 4 (ACL role row of a new role by name): the name form bound to the new role's sys_id on the instance too, not only in the build.
- Item 8 (row count by `sys_metadata`): 17 rows, so the role, the ACL role row and the audience link row are all counted.
- Item 10 (V06 on the role row): no V06 came; the read-back had only the expected V02 note.
- Items 3 and 6 (AND of two roles in one audience; no link-row template): the design with `itil` alone and the four link fields works for admin; non-admin views wait for N.
